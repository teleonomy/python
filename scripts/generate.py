"""Generate the typed client, the reference and the operation index from openapi.yaml.

It stops on anything it has no rule for: a new service, two symbols with one
name, or a schema keyword that the types would silently drop.
"""

from __future__ import annotations

import builtins
import hashlib
import json
import keyword
import re
import subprocess
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "src" / "teleonomy" / "_generated"
HEADER = "# Generated from the public OpenAPI contract by scripts/generate.py.\n"

SERVICES = {
    "Functions": "functions",
    "Skill": "skills",
    "AgentConfig": "agent_config",
    "Auth": "auth",
    "Billing": "billing",
    "Credential": "credentials",
    "EnvironmentVariable": "environment_variables",
    "Identity": "identities",
    "ManagedIdentity": "identities",
    "Machine": "machines",
    "NetworkPolicy": "network_policy",
    "Organization": "organizations",
    "Project": "projects",
    "Provider": "providers",
    "Session": "sessions",
    "SshKey": "ssh_keys",
    "Token": "tokens",
    "Usage": "usage",
    "Volume": "volumes",
}
METHODS = {
    "CreateFunction": "create",
    "GetFunction": "get",
    "UpdateFunction": "update",
    "DeleteFunction": "delete",
    "CallFunction": "call",
    "InvokeFunction": "invoke",
    "GetIdentity": "get",
    "CreateManagedIdentity": "create_managed",
    "DeleteManagedIdentity": "delete_managed",
}
STANDARD = ("Get List Create Update Delete Start Stop Wake Suspend Expunge Undelete Revoke").split()
# Two packages have an Identity. identities.get and list return the directory's,
# which keeps the name. The Go SDK uses the same two names.
TYPE_NAMES = {"teleonomy.identities.v1.Identity": "AccessIdentity"}

SCHEMA_KEYS = {
    "$ref", "additionalProperties", "description", "enum", "examples", "format", "items",
    # `not` says which fields exclude each other, which a TypedDict cannot express.
    "not", "oneOf", "pattern", "properties", "readOnly", "required", "title", "type", "writeOnly",
}  # fmt: skip
SCALARS = {
    ("string", None): "str",
    ("string", "byte"): "str",
    ("string", "date-time"): "str",
    ("string", "int64"): "str",
    ("integer", None): "int",
    ("integer", "int32"): "int",
    ("number", None): "float",
    ("number", "double"): "float",
    ("boolean", None): "bool",
}
OPERATION_KEYS = {
    "description", "operationId", "parameters", "requestBody", "responses", "summary", "tags",
    "x-teleonomy-stage",
}  # fmt: skip


def snake(name: str) -> str:
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower()


def argument(name: str) -> str:
    """The rule for arguments: snake_case, and an underscore after a keyword.

    A builtin such as `filter` keeps its name, as an argument hides it only from
    the generated body.
    """
    name = snake(name)
    if not name.isidentifier():
        raise SystemExit(f"Not a Python argument: {name}")
    return name + "_" if keyword.iskeyword(name) else name


def only(what: str, given: Any, known: set[str]) -> None:
    if unknown := set(given) - known:
        raise SystemExit(f"Unsupported {what}: {sorted(unknown)}")


def docstring(*parts: str, indent: str) -> str:
    """A docstring of the parts that have text, or nothing."""
    # The contract's text has one space before each line after the first.
    text = "\n\n".join(re.sub(r"\n ", "\n", part).strip() for part in parts if part.strip())
    if not text:
        return ""
    text = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
    if text.endswith('"'):
        text += " "
    lines = text.split("\n")
    close = f"\n{indent}" if len(lines) > 1 else ""
    body = "\n".join([lines[0], *(indent + line if line.strip() else "" for line in lines[1:])])
    return f'{indent}"""{body}{close}"""\n'


def union(options: Iterable[str]) -> str:
    return " | ".join(sorted(options, key=lambda option: option == "None"))


class Types:
    """Python types for the contract's schemas."""

    def __init__(self, schemas: dict[str, Any]) -> None:
        self.schemas = schemas
        self.code: dict[str, str] = {}
        self.names: dict[str, str] = {}
        for full in schemas:
            short = re.sub(r"^(teleonomy\.\w+\.v\d+|google\.\w+)\.", "", full)
            self.names[full] = TYPE_NAMES.get(full, short.replace(".", ""))
        for full, schema in schemas.items():
            self.define(self.names[full], schema)

    def ref(self, schema: Any) -> str:
        """The contract's name of a referenced schema."""
        name = str(schema.get("$ref", "")).removeprefix("#/components/schemas/")
        if name not in self.schemas:
            raise SystemExit(f"Unsupported schema {json.dumps(schema)}")
        return name

    def define(self, name: str, schema: Any) -> None:
        if not name.isidentifier() or name in self.code:
            raise SystemExit(f"Choose another type name for {name}")
        self.code[name] = ""  # Keeps the name while nested types are defined.
        description = schema.get("description", "")
        if schema.get("type") != "object":
            newer = "A newer server can send other values." if "enum" in schema else ""
            alias = f"{name}: TypeAlias = {self.expression(schema, name)}\n"
            self.code[name] = alias + docstring(description, newer, indent="")
            return
        only(f"schema keyword in {name}", schema, SCHEMA_KEYS)
        if schema.get("additionalProperties", False) is not False:
            raise SystemExit(f"Unsupported open object {name}")
        required = set(schema.get("required", []))
        properties = schema.get("properties", {})
        only(f"required field in {name}", required, set(properties))
        fields = []
        for key, value in properties.items():
            if not key.isidentifier() or keyword.iskeyword(key) or key.startswith("__"):
                raise SystemExit(f"Unsupported field name {name}.{key}")
            kind = self.expression(value, name + key[0].upper() + key[1:])
            if re.search(r"\b[A-Z]\w+", re.sub(r"Literal\[.*?\]|\b(Any|None)\b", "", kind)):
                kind = json.dumps(kind)  # The class may come later in the file.
            notes = []
            if value.get("readOnly"):
                notes.append("Output only.")
            if value.get("writeOnly"):
                notes.append("Input only.")
            if value.get("format") == "int64":
                notes.append("A 64-bit integer, as a decimal string.")
            if value.get("format") == "byte":
                notes.append("Base64.")
            fields.append(
                f"    {key}: {f'Required[{kind}]' if key in required else kind}\n"
                + docstring(value.get("description", ""), " ".join(notes), indent="    ")
            )
        self.code[name] = (
            f"class {name}(TypedDict, total=False):\n"
            + docstring(description, indent="    ")
            + "".join(fields)
            + ("" if fields or description.strip() else "    pass\n")
        )

    def expression(self, schema: Any, name: str) -> str:
        """The type of a value. `name` is for an object type defined in place."""
        only(f"schema keyword in {name}", schema, SCHEMA_KEYS)
        if "$ref" in schema:
            return self.names[self.ref(schema)]
        if "oneOf" in schema:
            return union(self.expression(option, name) for option in schema["oneOf"])
        kind = schema.get("type")
        if isinstance(kind, list):
            return union(self.expression({**schema, "type": k}, name) for k in kind)
        if "enum" in schema:
            if kind != "string":
                raise SystemExit(f"Unsupported enum {name}")
            return f"Literal[{', '.join(json.dumps(value) for value in schema['enum'])}]"
        if kind == "array":
            return f"list[{self.expression(schema['items'], name) if 'items' in schema else 'Any'}]"
        if kind == "object":
            if "properties" in schema:
                self.define(name, schema)
                return name
            values = schema.get("additionalProperties")
            if values is True:
                return "dict[str, Any]"
            if isinstance(values, dict):
                return f"dict[str, {self.expression(values, name)}]"
        if kind == "null":
            return "None"
        scalar = SCALARS.get((str(kind), schema.get("format")))
        if not scalar:
            raise SystemExit(f"Unsupported schema {name}: {json.dumps(schema)}")
        return scalar

    def qualified(self, schema: Any, name: str) -> str:
        """An expression for a module that imports the types module."""
        if "$ref" in schema:
            return "types." + self.expression(schema, name)
        return self.expression(schema, name)


def content(holder: Any) -> Any:
    if set(holder["content"]) != {"application/json"}:
        raise SystemExit(f"Unsupported media type {list(holder['content'])}")
    return holder["content"]["application/json"]["schema"]


class Generator:
    def __init__(self, spec: Any, digest: str) -> None:
        self.types = Types(spec["components"]["schemas"])
        self.index: dict[str, dict[str, str]] = {}
        # Group, then method, to the code of the sync and the async client.
        self.groups: dict[str, dict[str, tuple[str, str]]] = {}
        self.reference = [
            "# Teleonomy Python reference",
            "",
            f"OpenAPI SHA-256: `{digest}`",
            "",
            "`Teleonomy` and `AsyncTeleonomy` have the same methods. `AsyncTeleonomy` returns "
            "awaitables, and async iterators from the methods that iterate. Pass path IDs in "
            "order, then the JSON body when shown. The arguments after `*` are keywords, and "
            "every method also takes `timeout`. Result types are in `teleonomy.types`. Errors "
            "are `TeleonomyError`, or `ValueError` for an argument that is not a resource ID.",
            "",
            "| Method | HTTP | Result | Operation ID |",
            "|---|---|---|---|",
        ]
        for path, item in spec["paths"].items():
            only(f"path item {path}", item, {"get", "post", "put", "patch", "delete"})
            for verb, operation in item.items():
                self.operation(path, verb.upper(), operation)

    def add(self, group: str, method: str, sync: str, asynchronous: str) -> None:
        methods = self.groups.setdefault(group, {})
        if method in methods:
            raise SystemExit(f"Duplicate SDK method {group}.{method}")
        methods[method] = (sync, asynchronous)

    def operation(self, path: str, verb: str, op: Any) -> None:
        only(f"operation keyword at {verb} {path}", op, OPERATION_KEYS)
        operation_id = op.get("operationId")
        if not operation_id or operation_id in self.index:
            raise SystemExit(f"Missing or duplicate operation ID at {path}")
        match = re.search(r"\.([A-Za-z]+)Service\.([A-Za-z0-9]+)$", operation_id)
        if not match or match[1] not in SERVICES:
            raise SystemExit(f"Choose a public namespace for {operation_id}")
        service, rpc = match.groups()
        group = SERVICES[service]
        standard = next(
            (
                action
                for action in STANDARD
                if rpc == action + service or (action == "List" and rpc == "List" + pascal(group))
            ),
            rpc,
        )
        method = METHODS.get(rpc) or argument(standard)

        only(f"response of {operation_id}", op["responses"], {"200", "default"})
        result = self.types.ref(content(op["responses"]["200"]))
        result_type = self.types.names[result]
        parameters = op.get("parameters", [])
        for parameter in parameters:
            only(
                f"parameter keyword in {operation_id}",
                parameter,
                {"name", "in", "description", "required", "schema"},
            )
            only(f"parameter place in {operation_id}", [parameter["in"]], {"path", "query"})
        keys = re.findall(r"\{(\w+)\}", path)
        if keys != [p["name"] for p in parameters if p["in"] == "path"]:
            raise SystemExit(f"Path parameters differ from the path of {operation_id}")

        # Each argument: its name, its declaration, and how the reference shows it.
        ids = [argument(key) for key in keys]
        positional = [(name, f"{name}: str", name) for name in ids]
        request = [json.dumps(verb), path_expression(path)]
        if "requestBody" in op:
            body = content(op["requestBody"])
            if "$ref" in body:
                body_type = self.types.names[self.types.ref(body)]
            else:
                body_type = body["title"]
                self.types.define(body_type, body)
            positional.append(("body", f"body: types.{body_type}", f"body: {body_type}"))
            request.append("body=body")
        query = [p for p in parameters if p["in"] == "query"]
        options = []
        described = []
        for parameter in sorted(query, key=lambda p: not p.get("required")):
            name = argument(parameter["name"])
            kind = self.types.qualified(parameter["schema"], operation_id)
            target = parameter["schema"]
            while "$ref" in target:
                target = self.types.schemas[self.types.ref(target)]
            if target.get("type") not in ("string", "integer", "boolean"):
                raise SystemExit(f"Unsupported query parameter {operation_id} {name}")
            if parameter.get("required"):
                options.append((name, f"{name}: {kind}", name))
            else:
                options.append((name, f"{name}: {kind} | None = None", f"{name}=None"))
            text = re.sub(r"\s+", " ", parameter.get("description", "")).strip()
            if text not in ("", "(OPTIONAL)"):
                described.append(f"    {name}: {text}")
        if query:
            pairs = (f"{json.dumps(p['name'])}: {argument(p['name'])}" for p in query)
            request.append("query={" + ", ".join(pairs) + "}")
        request.append("timeout=timeout")
        if not self.types.schemas[result].get("properties"):
            request.append("empty=True")
        names = [name for name, _, _ in [*positional, *options]] + ["self", "timeout"]
        if len(names) != len(set(names)):
            raise SystemExit(f"Duplicate argument in {operation_id}: {names}")

        alpha = op.get("x-teleonomy-stage") == "alpha"
        if "x-teleonomy-stage" in op and not alpha:
            raise SystemExit(f"Unsupported stage of {operation_id}")
        self.index[operation_id] = {
            "method": verb,
            "path": path,
            "symbol": f"{group}.{method}",
            **({"stage": "alpha"} if alpha else {}),
        }

        def signature(name: str, options: list[tuple[str, str, str]], returns: str) -> str:
            declared = ["self", *(d for _, d, _ in positional), "*", *(d for _, d, _ in options)]
            declared.append("timeout: Timeout | None = None")
            return f"def {name}({', '.join(declared)}) -> {returns}:\n"

        def shown(name: str, options: list[tuple[str, str, str]]) -> str:
            arguments = [s for _, _, s in positional]
            if options:
                arguments += ["*", *(s for _, _, s in options)]
            return f"`{group}.{name}({', '.join(arguments)})`"

        def documented(first: str, options: list[tuple[str, str, str]]) -> str:
            stage = "Alpha. Requires an enabled deployment." if alpha else ""
            kept = [
                line for line in described if line.split(":")[0].strip() in {o[0] for o in options}
            ]
            arguments = "\n".join(["Args:", *kept]) if kept else ""
            # docstring() removes the one space that the contract puts before a line.
            return docstring(
                first,
                stage,
                op.get("description", ""),
                arguments.replace("\n", "\n "),
                indent=" " * 8,
            )

        call = f"self._http.request({', '.join(request)})"
        returns = f"types.{result_type}"
        text = documented(op["summary"] + ".", options)
        head = signature(method, options, returns) + text
        self.add(
            group,
            method,
            f"    {head}        return cast({returns}, {call})\n",
            f"    async {head}        return cast({returns}, await {call})\n",
        )
        self.reference.append(
            f"| {shown(method, options)} | `{verb} {path}` | `{result_type}` | "
            f"`{operation_id}`{' (alpha)' if alpha else ''} |"
        )

        properties = self.types.schemas[result].get("properties", {})
        if "nextPageToken" not in properties or not any(p["name"] == "pageToken" for p in query):
            return
        lists = [key for key, value in properties.items() if value.get("type") == "array"]
        if len(lists) != 1:
            raise SystemExit(f"Choose a page collection for {operation_id}")
        field = lists[0]
        item = self.types.qualified(properties[field]["items"], operation_id)
        filters = [option for option in options if option[0] != "page_token"]
        arguments = [*ids, *(["body"] if "requestBody" in op else [])]
        arguments += [f"{name}={name}" for name, _, _ in filters] + ["timeout=timeout"]
        load = (
            f"lambda page_token: self.{method}({', '.join([*arguments, 'page_token=page_token'])})"
        )
        items = f"{method}_items"
        text = documented(
            f"{op['summary']}, one at a time. It fetches a page when it gets there.", filters
        )
        load += f", {json.dumps(field)}"
        self.add(
            group,
            items,
            f"    {signature(items, filters, f'Iterator[{item}]')}{text}"
            f"        return iterate({load})\n",
            f"    {signature(items, filters, f'AsyncIterator[{item}]')}{text}"
            f"        return aiterate({load})\n",
        )
        every = f"{method}_all"
        text = documented(f"{op['summary']}, from every page, in one list.", filters)
        source = f"self.{items}({', '.join(arguments)})"
        # `list` in these classes is the method.
        returns = f"builtins.list[{item}]"
        head = signature(every, filters, returns) + text
        self.add(
            group,
            every,
            f"    {head}        return list({source})\n",
            f"    async {head}        return [item async for item in {source}]\n",
        )
        self.reference.append(
            f"| {shown(items, filters)} | Paginated helper | Iterator of {field} | |"
        )
        self.reference.append(
            f"| {shown(every, filters)} | Paginated helper | List of all {field} | |"
        )

    def resources(self, asynchronous: bool) -> str:
        prefix = "Async" if asynchronous else ""
        iterators = "AsyncIterator" if asynchronous else "Iterator"
        code = [
            HEADER,
            "from __future__ import annotations\n",
            f"import builtins\nfrom collections.abc import {iterators}\nfrom typing import cast\n",
            f"from .._http import {prefix}Http, Timeout, segment\n"
            f"from .._pages import {'aiterate' if asynchronous else 'iterate'}\n"
            "from . import types\n",
        ]
        for group, methods in self.groups.items():
            code.append(
                f"class {prefix}{pascal(group)}:\n"
                f"    def __init__(self, http: {prefix}Http) -> None:\n        self._http = http\n"
            )
            code += [pair[asynchronous] for pair in methods.values()]
        members = (
            f"        self.{group} = {prefix}{pascal(group)}(http)\n" for group in self.groups
        )
        code.append(
            f"class {prefix}Resources:\n    def __init__(self, http: {prefix}Http) -> None:\n"
            + "".join(members)
        )
        return "\n".join(code)

    def models(self) -> str:
        names = sorted(self.types.code)
        if clash := [name for name in names if hasattr(builtins, name)]:
            raise SystemExit(f"Choose another type name for {clash}")
        return "\n".join(
            [
                HEADER,
                "from typing import Any, Literal, Required, TypeAlias, TypedDict\n",
                f"__all__ = {json.dumps(names)}\n",
                *(self.types.code[name] for name in names),
            ]
        )


def pascal(name: str) -> str:
    return "".join(word.capitalize() for word in name.split("_"))


def path_expression(path: str) -> str:
    if "{" not in path:
        return json.dumps(path)
    return 'f"' + re.sub(r"\{(\w+)\}", lambda m: f"{{segment({argument(m[1])})}}", path) + '"'


def main() -> None:
    source = (ROOT / "openapi.yaml").read_bytes()
    spec = yaml.safe_load(source)
    if [server["url"] for server in spec.get("servers", [])] != ["https://api.teleonomy.com"]:
        raise SystemExit("Expected the public Teleonomy API specification")
    generator = Generator(spec, hashlib.sha256(source).hexdigest())
    files = {
        "__init__.py": HEADER,
        "types.py": generator.models(),
        "resources.py": generator.resources(False),
        "async_resources.py": generator.resources(True),
    }
    OUTPUT.mkdir(exist_ok=True)
    for name, code in files.items():
        (OUTPUT / name).write_text(code, encoding="utf-8")
    ruff = [sys.executable, "-m", "ruff"]
    subprocess.run([*ruff, "check", "--quiet", "--fix", str(OUTPUT)], check=True, cwd=ROOT)
    subprocess.run([*ruff, "format", "--quiet", str(OUTPUT)], check=True, cwd=ROOT)
    (ROOT / "operations.json").write_text(
        json.dumps(generator.index, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "REFERENCE.md").write_text("\n".join(generator.reference) + "\n", encoding="utf-8")
    print(f"Generated {len(generator.index)} public operations")


if __name__ == "__main__":
    main()
