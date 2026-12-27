from __future__ import annotations

from typing import Any

import httpx


class TeleonomyError(Exception):
    """A call that the API refused, or that did not get a valid answer.

    `status` is the HTTP status, and 0 when no usable response arrived.
    `code` is the API's reason, or a default for the status. `metadata` has what a
    caller needs to act on some codes, such as the `run` that `RUN_NOT_FINISHED`
    names, and is empty for the others. `__cause__` is the exception from httpx or
    the JSON parser, when there is one.
    """

    status: int
    code: str
    message: str
    metadata: dict[str, str]

    def __init__(
        self, status: int, code: str, message: str, metadata: dict[str, str] | None = None
    ) -> None:
        # Passing every argument on keeps the error picklable.
        super().__init__(status, code, message, metadata)
        self.status = status
        self.code = code
        self.message = message
        self.metadata = metadata or {}

    def __str__(self) -> str:
        return self.message


_TIMEOUT = ("timeout", "The request timed out.")
_UNAVAILABLE = ("service_unavailable", "The service is temporarily unavailable.")
_DEFAULTS = {
    400: ("invalid_argument", "The request was invalid."),
    401: ("unauthenticated", "Sign in to continue."),
    403: ("permission_denied", "You do not have permission to do this."),
    404: ("not_found", "The requested resource was not found."),
    408: _TIMEOUT,
    409: ("conflict", "The request conflicts with the current resource state."),
    429: ("rate_limited", "Too many requests. Try again later."),
    500: ("internal", "The service encountered an internal error."),
    502: _UNAVAILABLE,
    503: _UNAVAILABLE,
    504: _TIMEOUT,
}


def _nonblank(value: Any) -> str | None:
    return value if isinstance(value, str) and value.strip() else None


def _strings(value: Any) -> dict[str, str]:
    if not isinstance(value, dict):
        return {}
    return {key: item for key, item in value.items() if isinstance(item, str)}


def http_error(status: int, body: Any) -> TeleonomyError:
    # The control API sends {"error": {"code", "message", "metadata"}}. A proxy
    # can send plain text or HTML instead. Never use that body as a user-facing message.
    detail = body.get("error") if isinstance(body, dict) else None
    if not isinstance(detail, dict):
        detail = {}
    code, message = _DEFAULTS.get(status, ("unknown", f"Request failed (HTTP {status})."))
    return TeleonomyError(
        status,
        _nonblank(detail.get("code")) or code,
        _nonblank(detail.get("message")) or message,
        _strings(detail.get("metadata")),
    )


def invalid_response(
    status: int = 0, message: str = "The service returned an invalid response."
) -> TeleonomyError:
    return TeleonomyError(status, "invalid_response", message)


def request_error(cause: httpx.RequestError) -> TeleonomyError:
    if isinstance(cause, httpx.TimeoutException):
        return TeleonomyError(0, *_TIMEOUT)
    return TeleonomyError(0, "network_error", "Could not reach the service.")
