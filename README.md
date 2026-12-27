# Teleonomy Python SDK

A client for the public Teleonomy REST API, for synchronous code and asyncio. The package is fully typed. The [method reference](https://github.com/teleonomy/python/blob/main/REFERENCE.md) and a [machine-readable operation index](https://github.com/teleonomy/python/blob/main/operations.json) are generated from the same contract as the code.

## Install

Use Python 3.11 or newer. The one runtime dependency is [httpx](https://www.python-httpx.org/).

```sh
pip install teleonomy
```

## List your machines

Set `TELEONOMY_TOKEN` to a project-scoped service token and `TELEONOMY_PROJECT` to the project's ID. Keep tokens out of source files.

```python
import os

from teleonomy import Teleonomy

with Teleonomy(token=os.environ["TELEONOMY_TOKEN"]) as tel:
    for machine in tel.machines.list_all(os.environ["TELEONOMY_PROJECT"]):
        print(machine.get("name"), machine.get("state"))
```

`AsyncTeleonomy` has the same methods for asyncio:

```python
import asyncio
import os

from teleonomy import AsyncTeleonomy


async def main():
    async with AsyncTeleonomy(token=os.environ["TELEONOMY_TOKEN"]) as tel:
        async with asyncio.timeout(15):
            machines = await tel.machines.list_all(os.environ["TELEONOMY_PROJECT"])
    for machine in machines:
        print(machine.get("name"), machine.get("state"))


asyncio.run(main())
```

The default API origin is `https://api.teleonomy.com`. Set `base_url` only to an origin you trust with your token. Use `http_client` to supply an `httpx.Client` or `httpx.AsyncClient` with your own proxy, certificates or transport; you close it yourself. Redirects are never followed.

Pass path IDs in order, then a JSON body where required, then options as keywords. Use `machines.list(project, page_size=10)` for one page and pass its `nextPageToken` back as `page_token`. Methods ending in `_all` collect the entire result in memory. They reject repeated page tokens.

## Bodies and results

Bodies and results are plain dicts with the names of the REST API. [`teleonomy.types`](https://github.com/teleonomy/python/blob/main/src/teleonomy/types.py) has a `TypedDict` for each object, so an editor completes the fields and shows their descriptions.

```python
import os

from teleonomy import Teleonomy
from teleonomy.types import Volume

change: Volume = {"sizeBytes": "21474836480"}
with Teleonomy(token=os.environ["TELEONOMY_TOKEN"]) as tel:
    volume = tel.volumes.update(
        os.environ["TELEONOMY_PROJECT"], "vol_1", change, update_mask="sizeBytes"
    )
    print(volume.get("sizeBytes"))
```

A field that you leave out is not sent. `None`, `False`, `0` and `""` in a body are sent as they are. A 64-bit integer is a string, as on the wire. The API leaves out some fields, so read an optional one with `get`. A field or an enum value that a newer server adds is kept.

## Errors and timeouts

Resource methods raise `TeleonomyError`. Inspect `status` and `code`. `metadata` has what some codes need: when `functions.call` ends with `RUN_NOT_FINISHED`, `metadata["run"]` names the run to wait for. A network error has status zero, and the httpx exception as `__cause__`. An ID that would change the request path, and a `base_url` that is not an origin, raise `ValueError`.

```python
import os

from teleonomy import Teleonomy, TeleonomyError

with Teleonomy(token=os.environ["TELEONOMY_TOKEN"]) as tel:
    try:
        tel.machines.get(os.environ["TELEONOMY_PROJECT"], "mch_missing", timeout=10)
    except TeleonomyError as error:
        print(error.status, error.code)
```

Requests are never automatically retried. Check the resource after a write timeout. The timeout is 90 seconds for the connection and for each read and write, because `functions.call` can hold its response for 55 seconds and `functions.wait_run` for 50. Set `timeout` on the client or on one call. It does not limit the whole call; with asyncio, `asyncio.timeout` does. Cancelling a task cancels its request, and `asyncio.CancelledError` propagates to the caller.

## Read large collections

Methods ending in `_items` iterate over a collection one page at a time. Breaking out of the loop avoids fetching further pages. They accept the same filters as the corresponding `_all` method.

```python
import os

from teleonomy import Teleonomy

with Teleonomy(token=os.environ["TELEONOMY_TOKEN"]) as tel:
    for machine in tel.machines.list_items(os.environ["TELEONOMY_PROJECT"], page_size=100):
        if machine.get("state") == "STATE_FAILED":
            print(machine.get("name"))
            break
```

With `AsyncTeleonomy`, use `async for`.

## Choose an environment

The API origin selects the environment. A token authenticates requests to that origin. The SDK never infers the environment from a token. When `base_url` is omitted the client connects to production. For tests against another deployment, require its URL, project and token together. Compare the URL with an independently configured trusted origin before constructing the client.

```python
import os

from teleonomy import Teleonomy


def create_test_client(trusted_origin: str) -> tuple[Teleonomy, str]:
    base_url = os.environ.get("TELEONOMY_API_URL")
    project = os.environ.get("TELEONOMY_PROJECT")
    token = os.environ.get("TELEONOMY_TOKEN")
    if (
        not (base_url and project and token)
        or base_url != trusted_origin
        or base_url.rstrip("/") == "https://api.teleonomy.com"
    ):
        raise RuntimeError("Expected a configured test environment")
    return Teleonomy(token=token, base_url=base_url), project
```

## Functions, skills and agent configuration

Use `functions`, `skills` and `agent_config` with an explicit API origin that serves these alpha operations. See [the generated reference](https://github.com/teleonomy/python/blob/main/REFERENCE.md) for methods and parameters.

## Build and test

Use [uv](https://docs.astral.sh/uv/). The repository includes the public OpenAPI snapshot and the code generated from it.

```sh
uv sync --locked
uv run python scripts/generate.py
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
uv build
```

The generator writes the types, both sets of resource methods, the reference and the operation index from the same document. The reference records the SHA-256 digest. It stops on a service without a public name, two symbols with one name, or a schema it does not support. To update the client, replace the snapshot with a reviewed public contract and rerun the generator and the tests. Review exported method names and schema changes before publishing.

## Contract updates

The public contract comes from [teleonomy/openapi](https://github.com/teleonomy/openapi). Verify the pinned copy with `shasum -a 256 -c openapi.yaml.sha256`. The sync workflow checks for changes daily and on demand. Set the repository variable `SDK_APP_CLIENT_ID` to the private GitHub App client ID. Configure workload federation for `teleonomy/python`, workflow `sync.yml`, branch `main`. The App needs Contents and Pull requests write access. Manual dispatch checks token scope even when the contract is unchanged. The generation job has no write credentials. A maintainer can also copy both contract files from the same reviewed revision, run the generator and the tests, and submit the contract, checksum and generated files together.

## Publishing

Configure the PyPI trusted publisher for `teleonomy` with GitHub owner `teleonomy`, repository `python`, workflow `publish.yml` and environment `pypi`. Restrict that environment to the main branch. Run Publish SDK on main with the exact version from pyproject.toml. The default run verifies the tested wheel and source distribution and uploads nothing. Enable Publish only for a reviewed, unreleased stable version. The publishing job uses OIDC and builds nothing.
