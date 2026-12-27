from __future__ import annotations

import asyncio
import inspect
import json
import pickle
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx
import pytest
import yaml

from teleonomy import AsyncTeleonomy, Teleonomy, TeleonomyError

ROOT = Path(__file__).parent.parent
Respond = Callable[[httpx.Request], httpx.Response]


def sync_client(respond: Respond, **options: Any) -> Teleonomy:
    return Teleonomy(http_client=httpx.Client(transport=httpx.MockTransport(respond)), **options)


def async_client(respond: Respond, **options: Any) -> AsyncTeleonomy:
    transport = httpx.MockTransport(respond)
    return AsyncTeleonomy(http_client=httpx.AsyncClient(transport=transport), **options)


def test_each_operation_sends_its_documented_request() -> None:
    contract = yaml.safe_load((ROOT / "openapi.yaml").read_text())
    index = json.loads((ROOT / "operations.json").read_text())
    seen: list[httpx.Request] = []

    def respond(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={})

    async def run() -> None:
        clients = [sync_client(respond, token="fixture"), async_client(respond, token="fixture")]
        for path, item in contract["paths"].items():
            for verb, op in item.items():
                group, method = index[op["operationId"]]["symbol"].split(".")
                ids = [key + "_id" for key in re.findall(r"\{(\w+)\}", path)]
                body = [{"example": "test"}] if "requestBody" in op else []
                query = {p["name"]: "value" for p in op.get("parameters", []) if p["in"] == "query"}
                options = {re.sub("([A-Z])", r"_\1", key).lower(): "value" for key in query}
                for client in clients:
                    result = getattr(getattr(client, group), method)(*ids, *body, **options)
                    assert (await result if inspect.isawaitable(result) else result) == {}
                    request = seen[-1]
                    assert request.method == verb.upper()
                    assert (request.url.scheme, request.url.host) == ("https", "api.teleonomy.com")
                    assert request.url.path == re.sub(r"\{(\w+)\}", r"\1_id", path)
                    assert dict(request.url.params) == query
                    assert request.headers["Authorization"] == "Bearer fixture"
                    assert [json.loads(request.content)] == body if body else not request.content

    asyncio.run(run())
    assert len(seen) == 2 * len(index)


def test_iterating_fetches_pages_on_demand() -> None:
    calls = 0

    def respond(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        page = {"machines": [{"name": "a"}, {"name": "b"}], "nextPageToken": str(calls)}
        return httpx.Response(200, json=page)

    items = sync_client(respond).machines.list_items("p")
    assert calls == 0
    assert [next(items)["name"], next(items)["name"]] == ["a", "b"]
    assert calls == 1
    next(items)
    assert calls == 2

    async def run() -> None:
        async for machine in async_client(respond).machines.list_items("p"):
            assert machine["name"] == "a"
            break

    asyncio.run(run())
    assert calls == 3


@pytest.mark.parametrize("page", [{"machines": "wrong"}, {"nextPageToken": 2}])
def test_an_invalid_page_is_not_a_partial_list(page: Any) -> None:
    with pytest.raises(TeleonomyError) as caught:
        sync_client(lambda _: httpx.Response(200, json=page)).machines.list_all("p")
    assert caught.value.code == "invalid_response"


def test_only_the_configured_origin_gets_the_token() -> None:
    seen = []

    def respond(request: httpx.Request) -> httpx.Response:
        seen.append((request.url.host, request.headers["Authorization"]))
        return httpx.Response(307, headers={"Location": "https://elsewhere.example/"})

    # The rules hold even when the injected client has others.
    http = httpx.Client(
        transport=httpx.MockTransport(respond),
        follow_redirects=True,
        auth=("user", "password"),
        base_url="https://elsewhere.example",
    )
    for origin in ("https://api.teleonomy.com", "https://api.example.test"):
        with pytest.raises(TeleonomyError) as caught:
            Teleonomy("fixture", origin, http_client=http).machines.get("p", "m")
        assert (caught.value.status, caught.value.code) == (0, "network_error")
        assert isinstance(caught.value.__cause__, httpx.TooManyRedirects)
    assert seen == [
        ("api.teleonomy.com", "Bearer fixture"),
        ("api.example.test", "Bearer fixture"),
    ]


@pytest.mark.parametrize(
    "origin",
    [
        "",
        "api.teleonomy.com",
        "http://api.teleonomy.com",
        "http://localhost.example",
        "https://api.teleonomy.com/v1",
        "https://api.teleonomy.com/?a=b",
        "https://api.teleonomy.com/#a",
        "https://user@api.teleonomy.com",
        "https://api.teleonomy.com:port",
    ],
)
def test_other_origins_are_refused(origin: str) -> None:
    with pytest.raises(ValueError, match="HTTPS API origin"):
        Teleonomy(base_url=origin)


def test_a_token_that_no_header_can_carry_is_refused_without_showing_it() -> None:
    with pytest.raises(ValueError, match="token") as caught:
        Teleonomy("tel_st_secret\nX-Other: 1")
    assert "secret" not in str(caught.value)


def test_an_id_stays_one_path_segment() -> None:
    def respond(request: httpx.Request) -> httpx.Response:
        assert request.url.raw_path == b"/v1/projects/a%252F%20%C3%A9/machines/m"
        return httpx.Response(200, json={})

    sync_client(respond).machines.get("a%2F é", "m")
    for bad in ("", ".", "..", "a/b", "a\\b", "a?b", "a#b"):
        with pytest.raises(ValueError, match="resource ID"):
            sync_client(respond).machines.get("p", bad)


def test_a_timeout_is_a_teleonomy_error_with_its_cause() -> None:
    def respond(request: httpx.Request) -> httpx.Response:
        assert request.extensions["timeout"]["read"] == 5
        raise httpx.ReadTimeout("late", request=request)

    with pytest.raises(TeleonomyError) as caught:
        sync_client(respond).machines.create("p", {}, timeout=5)
    error = caught.value
    assert (error.status, error.code) == (0, "timeout")
    assert isinstance(error.__cause__, httpx.ReadTimeout)
    copy = pickle.loads(pickle.dumps(error))
    assert (copy.status, copy.code, str(copy)) == (0, "timeout", error.message)


def test_cancelling_a_task_cancels_its_request() -> None:
    async def run() -> None:
        started = asyncio.Event()
        stopped = False

        async def respond(request: httpx.Request) -> httpx.Response:
            nonlocal stopped
            started.set()
            try:
                await asyncio.Event().wait()
            finally:
                stopped = True
            raise AssertionError

        http = httpx.AsyncClient(transport=httpx.MockTransport(respond))
        async with http, AsyncTeleonomy(http_client=http) as tel:
            task = asyncio.create_task(tel.machines.list_all("p"))
            await started.wait()
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task
            assert stopped

    asyncio.run(run())
