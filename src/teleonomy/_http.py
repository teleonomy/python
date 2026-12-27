from __future__ import annotations

import json
from collections.abc import Mapping
from http.cookiejar import CookieJar, DefaultCookiePolicy
from typing import Any, NoReturn, TypedDict
from urllib.parse import quote

import httpx

from ._errors import http_error, invalid_response, request_error

Timeout = float | httpx.Timeout

DEFAULT_BASE_URL = "https://api.teleonomy.com"
# functions.call can hold its response for 55 seconds and functions.wait_run for
# 50. The httpx default of 5 seconds would lose their results.
DEFAULT_TIMEOUT = 90.0

_REDIRECTS = {301, 302, 303, 307, 308}


def segment(value: str) -> str:
    """One path segment. An ID that would change the path is refused."""
    if not isinstance(value, str) or value in ("", ".", "..") or any(c in value for c in "\\/?#"):
        raise ValueError("Expected a resource ID")
    return quote(value, safe="!~*'()")


def _origin(base_url: str) -> httpx.URL:
    try:
        # The parser that sends the request also decides where it goes.
        url = httpx.URL(base_url)
    except (httpx.InvalidURL, TypeError):
        url = httpx.URL("")
    local = url.scheme == "http" and url.host in ("localhost", "127.0.0.1", "::1")
    if (
        not url.host
        or not (url.scheme == "https" or local)
        or url.path not in ("", "/")
        or url.query
        or url.fragment
        or url.userinfo.strip(b":")
    ):
        raise ValueError("Expected an HTTPS API origin or local HTTP server.")
    return httpx.URL(scheme=url.scheme, host=url.host, port=url.port)


def _headers(token: str | None) -> dict[str, str]:
    token = (token or "").strip()
    if not (token.isascii() and token.isprintable()):
        raise ValueError("The token has characters that a header cannot carry.")
    return {"Authorization": f"Bearer {token}"} if token else {}


class ClientOptions(TypedDict):
    cookies: CookieJar
    trust_env: bool


def _parse(content: bytes) -> Any:
    def refuse(constant: str) -> NoReturn:
        raise ValueError(f"{constant} is not JSON")

    return json.loads(content.decode("utf-8-sig", "replace"), parse_constant=refuse)


def _result(response: httpx.Response, empty: bool) -> dict[str, Any]:
    status = response.status_code
    if status in _REDIRECTS:
        cause = httpx.TooManyRedirects("Redirects are not followed.", request=response.request)
        raise request_error(cause) from cause
    if not response.is_success:
        try:
            body = _parse(response.content)
        except (ValueError, RecursionError):
            body = None
        raise http_error(status, body)
    if status == 204 or not response.content:
        # Only an operation that returns nothing may leave the body out.
        if empty:
            return {}
        raise invalid_response(status)
    try:
        data = _parse(response.content)
    except (ValueError, RecursionError) as cause:
        raise invalid_response() from cause
    if not isinstance(data, dict):
        raise invalid_response(status)
    return data


class _Config:
    def __init__(self, token: str | None, base_url: str, timeout: Timeout) -> None:
        self.origin = _origin(base_url)
        self.headers = _headers(token)
        self.timeout = timeout

    def client_options(self) -> ClientOptions:
        return {
            # The token is the only credential: keep no cookie that a response sets.
            "cookies": CookieJar(DefaultCookiePolicy(allowed_domains=[])),
            # A proxy sees plain HTTP, so it must not carry the token to a local server.
            "trust_env": self.origin.scheme == "https",
        }

    def build(
        self,
        client: httpx.Client | httpx.AsyncClient,
        method: str,
        path: str,
        query: Mapping[str, str | int | bool | None],
        body: Any,
        timeout: Timeout | None,
    ) -> httpx.Request:
        return client.build_request(
            method,
            self.origin.join(path),
            params={key: value for key, value in query.items() if value is not None} or None,
            json=body,
            headers=self.headers,
            timeout=self.timeout if timeout is None else timeout,
        )


class Http:
    def __init__(
        self, token: str | None, base_url: str, timeout: Timeout, client: httpx.Client | None
    ) -> None:
        self._config = _Config(token, base_url, timeout)
        self._owned = client is None
        self._client = client or httpx.Client(**self._config.client_options())

    def request(
        self,
        method: str,
        path: str,
        *,
        query: Mapping[str, str | int | bool | None] | None = None,
        body: Any = None,
        timeout: Timeout | None = None,
        empty: bool = False,
    ) -> object:
        request = self._config.build(self._client, method, path, query or {}, body, timeout)
        try:
            # auth=None keeps the auth of an injected client off the token's header.
            response = self._client.send(request, auth=None, follow_redirects=False)
        except httpx.RequestError as cause:
            raise request_error(cause) from cause
        return _result(response, empty)

    def close(self) -> None:
        if self._owned:
            self._client.close()


class AsyncHttp:
    def __init__(
        self, token: str | None, base_url: str, timeout: Timeout, client: httpx.AsyncClient | None
    ) -> None:
        self._config = _Config(token, base_url, timeout)
        self._owned = client is None
        self._client = client or httpx.AsyncClient(**self._config.client_options())

    async def request(
        self,
        method: str,
        path: str,
        *,
        query: Mapping[str, str | int | bool | None] | None = None,
        body: Any = None,
        timeout: Timeout | None = None,
        empty: bool = False,
    ) -> object:
        request = self._config.build(self._client, method, path, query or {}, body, timeout)
        try:
            response = await self._client.send(request, auth=None, follow_redirects=False)
        except httpx.RequestError as cause:
            raise request_error(cause) from cause
        return _result(response, empty)

    async def close(self) -> None:
        if self._owned:
            await self._client.aclose()
