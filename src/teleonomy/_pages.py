from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from typing import Any

from ._errors import invalid_response


class _Cursor:
    """Reads pages. The server owns its cursors, so they are opaque here.

    A repeated cursor is an error: following it would loop, and stopping at it
    would return a list that only looks complete.
    """

    def __init__(self, field: str) -> None:
        self.field = field
        self.token: str | None = None
        self.seen: set[str] = set()

    def read(self, page: Mapping[str, object]) -> list[Any]:
        items = page.get(self.field, [])
        token = page.get("nextPageToken", "")
        if not isinstance(items, list) or not isinstance(token, str):
            raise invalid_response(message="Invalid page collection or cursor.")
        self.token = token or None
        return items

    def advance(self) -> bool:
        if self.token is None:
            return False
        if self.token in self.seen:
            raise invalid_response(message="The service returned a repeated page token.")
        self.seen.add(self.token)
        return True


def iterate(load: Callable[[str | None], Mapping[str, object]], field: str) -> Iterator[Any]:
    cursor = _Cursor(field)
    while True:
        yield from cursor.read(load(cursor.token))
        if not cursor.advance():
            return


async def aiterate(
    load: Callable[[str | None], Awaitable[Mapping[str, object]]], field: str
) -> AsyncIterator[Any]:
    cursor = _Cursor(field)
    while True:
        for item in cursor.read(await load(cursor.token)):
            yield item
        if not cursor.advance():
            return
