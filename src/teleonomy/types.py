"""The API's schemas: a TypedDict for each object and a Literal for each enum.

Keys are the names on the wire. Results are plain dicts, so a field or an enum
value that a newer server adds is kept as it came.
"""

from ._generated.types import *  # noqa: F403
