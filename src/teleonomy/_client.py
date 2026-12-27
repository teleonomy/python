from __future__ import annotations

from types import TracebackType
from typing import Self

import httpx

from ._generated.async_resources import AsyncResources
from ._generated.resources import Resources
from ._http import DEFAULT_BASE_URL, DEFAULT_TIMEOUT, AsyncHttp, Http


class Teleonomy(Resources):
    """Client for the public Teleonomy API.

    Args:
        token: A login or service token, sent only to `base_url`.
        base_url: An HTTPS origin, or HTTP on localhost. It gets the token, so use
            only an origin you trust.
        timeout: Seconds to wait for the connection, and for each read and write.
            It is not a limit on the whole call. Every method takes its own
            `timeout`, and `httpx.Timeout` sets the parts separately.
        http_client: Sends the requests, for a proxy, your own certificates or a
            test transport. The timeout and redirect rules here still apply, and
            closing it stays with you.

    Raises:
        ValueError: `base_url` is not such an origin, or no header can carry `token`.
    """

    def __init__(
        self,
        token: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: float | httpx.Timeout = DEFAULT_TIMEOUT,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._http = Http(token, base_url, timeout, http_client)
        super().__init__(self._http)

    def close(self) -> None:
        """Close the connections, except those of an injected `http_client`."""
        self._http.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()


class AsyncTeleonomy(AsyncResources):
    """Client for the public Teleonomy API on asyncio.

    It takes the arguments of `Teleonomy`, with an `httpx.AsyncClient` as
    `http_client`. Cancelling a call cancels its request.
    """

    def __init__(
        self,
        token: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: float | httpx.Timeout = DEFAULT_TIMEOUT,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._http = AsyncHttp(token, base_url, timeout, http_client)
        super().__init__(self._http)

    async def close(self) -> None:
        """Close the connections, except those of an injected `http_client`."""
        await self._http.close()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.close()
