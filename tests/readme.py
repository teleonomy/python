"""Run every Python example of the README with the installed package.

A local server stands in for the API. Pass the README's path.
"""

import json
import os
import re
import sys
import threading
from functools import partial
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any

import teleonomy

seen: list[str] = []


class Handler(BaseHTTPRequestHandler):
    def answer(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        seen.append(f"{self.command} {self.path}")
        assert self.headers["Authorization"] == "Bearer readme-token"
        status, result = 200, json.loads(body or "{}")
        if self.path.endswith("/mch_missing"):
            status, result = 404, {"error": {"code": "not_found", "message": "No such machine"}}
        elif self.command == "GET":
            result = {"machines": [{"name": "worker", "state": "STATE_FAILED"}]}
        data = json.dumps(result).encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    do_GET = do_PATCH = answer

    def log_message(self, format: str, *args: object) -> None:
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
origin = f"http://127.0.0.1:{server.server_address[1]}"
os.environ.update(
    TELEONOMY_TOKEN="readme-token", TELEONOMY_PROJECT="prj_demo", TELEONOMY_API_URL=origin
)

# The examples use the default origin, so give them another default.
package: Any = teleonomy
for name in ("Teleonomy", "AsyncTeleonomy"):
    setattr(package, name, partial(getattr(package, name), base_url=origin))

examples = re.findall(r"^```python\n(.*?)^```", Path(sys.argv[1]).read_text(), re.M | re.S)
for example in examples:
    # The last example annotates its result with the class that partial() hides.
    names: dict[str, Any] = {"__name__": "__main__"}
    exec("from __future__ import annotations\n" + example, names)
    if "create_test_client" in names:
        client, project = names["create_test_client"](origin)
        assert client.machines.list_all(project)
        try:
            names["create_test_client"]("https://other.example")
        except RuntimeError:
            pass
        else:
            raise AssertionError("Expected the untrusted origin to be refused")

assert len(examples) == 6, len(examples)
assert seen == [
    "GET /v1/projects/prj_demo/machines",
    "GET /v1/projects/prj_demo/machines",
    "PATCH /v1/projects/prj_demo/volumes/vol_1?updateMask=sizeBytes",
    "GET /v1/projects/prj_demo/machines/mch_missing",
    "GET /v1/projects/prj_demo/machines?pageSize=100",
    "GET /v1/projects/prj_demo/machines",
], seen
print(f"Ran {len(examples)} examples")
