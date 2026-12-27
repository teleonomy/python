"""An application of the installed package: type-checked, then run with nothing else."""

import asyncio

import httpx

from teleonomy import AsyncTeleonomy, Teleonomy, TeleonomyError
from teleonomy.types import Function, Machine, MachineState


def respond(request: httpx.Request) -> httpx.Response:
    if request.url.path != "/v1/projects/prj_demo/machines":
        return httpx.Response(404)
    machine = {"name": "sample", "state": "STATE_FROM_A_NEWER_SERVER", "newField": 1}
    return httpx.Response(200, json={"machines": [machine]})


transport = httpx.MockTransport(respond)

with Teleonomy(http_client=httpx.Client(transport=transport)) as client:
    machines: list[Machine] = client.machines.list_all("prj_demo")
    name: str | None = machines[0].get("name")
    state: MachineState | None = machines[0].get("state")
    assert (name, state) == ("sample", "STATE_FROM_A_NEWER_SERVER")
    assert dict(machines[0])["newField"] == 1
    try:
        client.machines.get("prj_demo", "mch_missing")
    except TeleonomyError as error:
        status: int = error.status
        assert (status, error.code) == (404, "not_found")
    else:
        raise AssertionError


async def main() -> None:
    http = httpx.AsyncClient(transport=transport)
    async with http, AsyncTeleonomy(http_client=http) as tel:
        names: list[str | None] = [m.get("name") async for m in tel.machines.list_items("prj_demo")]
        assert names == ["sample"]


asyncio.run(main())


# Check the types of the alpha services without calling them.
def alpha(tel: Teleonomy) -> str:
    function: Function = tel.functions.create(
        "prj_demo",
        {
            "identity": "projects/prj_demo/identities/prn_runner",
            "source": "export default { async run() {} }",
        },
    )
    tel.functions.call("prj_demo", "fn_1", {"body": {"any": ["json", 1, None]}})
    tel.agent_config.get("prj_demo", "prn_agent")
    tel.skills.get("prj_demo", "minutes")
    return function.get("name", "")
