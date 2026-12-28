"""The cases every language's SDK shares, against a real HTTP server."""

from __future__ import annotations

import asyncio
import json
import re
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlsplit

import pytest

from teleonomy import AsyncTeleonomy, Teleonomy, TeleonomyError

ROOT = Path(__file__).parent.parent
FIXTURES = json.loads((ROOT / "http-fixtures.json").read_text())
INDEX = json.loads((ROOT / "operations.json").read_text())


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, exchanges: list[Any]) -> None:
        super().__init__(("127.0.0.1", 0), Handler)
        self.exchanges = exchanges
        self.seen: list[Any] = []


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server: Server

    def answer(self) -> None:
        url = urlsplit(self.path)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        self.server.seen.append(
            {
                "method": self.command,
                "path": url.path,
                "query": dict(parse_qsl(url.query, keep_blank_values=True)),
                **({"json": json.loads(body)} if body else {}),
                "authorization": self.headers["Authorization"],
            }
        )
        exchanges = self.server.exchanges[len(self.server.seen) - 1 :]
        respond: Any = exchanges[0]["respond"] if exchanges else {"status": 500}
        self.close_connection = True
        if respond.get("drop"):
            return
        text = json.dumps(respond["json"]) if "json" in respond else respond.get("text", "")
        self.send_response(respond["status"])
        # Without this the client may reuse the connection just before it closes.
        self.send_header("Connection", "close")
        if "json" in respond:
            self.send_header("Content-Type", "application/json")
        if "location" in respond:
            self.send_header("Location", respond["location"])
        if respond["status"] != 204:
            self.send_header("Content-Length", str(len(text.encode())))
        self.end_headers()
        self.wfile.write(text.encode())

    do_GET = do_POST = do_PATCH = do_DELETE = answer

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def server(request: pytest.FixtureRequest) -> Iterator[Server]:
    with Server(request.param["exchanges"]) as server:
        threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
        yield server
        server.shutdown()


@pytest.mark.parametrize("client", ["sync", "async"])
@pytest.mark.parametrize(
    ("case", "server"),
    [pytest.param(case, case, id=case["name"]) for case in FIXTURES["cases"]],
    indirect=["server"],
)
def test_shared_case(
    case: Any, server: Server, client: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A proxy from the environment must not get the token of a local server.
    monkeypatch.setenv("HTTP_PROXY", "http://127.0.0.1:9")
    group, method = INDEX[case["operation"]]["symbol"].split(".")
    name = method + ("_all" if case["mode"] == "all" else "")
    arguments = [*case["path"], *([case["body"]] if "body" in case else [])]
    query = {
        re.sub("([A-Z])", r"_\1", key).lower(): value
        for key, value in case.get("query", {}).items()
    }
    options: Any = {
        "token": FIXTURES["token"],
        "base_url": f"http://127.0.0.1:{server.server_address[1]}",
    }

    async def call_async() -> Any:
        async with AsyncTeleonomy(**options) as tel:
            return await getattr(getattr(tel, group), name)(*arguments, **query)

    def call() -> Any:
        if client == "async":
            return asyncio.run(call_async())
        with Teleonomy(**options) as tel:
            return getattr(getattr(tel, group), name)(*arguments, **query)

    expect = case["expect"]
    if "refused" in expect:
        with pytest.raises(ValueError, match="resource ID"):
            call()
    elif "error" in expect:
        with pytest.raises(TeleonomyError) as caught:
            call()
        assert {key: getattr(caught.value, key) for key in expect["error"]} == expect["error"]
    else:
        assert call() == expect.get("items", expect.get("result"))
    authorization = f"Bearer {FIXTURES['token']}"
    assert server.seen == [
        {**exchange["request"], "authorization": authorization} for exchange in case["exchanges"]
    ]
