"""Contract adapter for generated eBay Python SDKs.

Runs from the SDK repository root after the SDK's dependencies are installed, imports the
package from ``src``, and calls public SDK methods against the runner's loopback mock.
See ../../README.md for the protocol.
"""

from __future__ import annotations

import asyncio
import base64
import importlib
import inspect
import json
import os
import re
import sys
import types
import typing
from pathlib import Path
from urllib.parse import urlsplit

from sdk_values import concrete, convert, decoded, graphql_input, kiota_model, type_hints

TOKEN = "contract-token"
CASE_HEADER = "X-Contract-Case-Id"
# Headers the generator leaves to the transport or RequestOptions instead of an argument.
NEGOTIATION = {"content-type", "accept", "content-language"}


def python_method_name(name: str) -> str:
    """Mirrors the generator's pythonSnakeIdentifier."""
    value = name.replace("GraphQL", "Graphql").replace("-", "_")
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    value = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", value)
    return value.lower()


def contract_path(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Missing {name}")
    return value


# --- SDK discovery -------------------------------------------------------------------------


def load_sdk(root: Path) -> types.ModuleType:
    source = root / "src"
    configured = os.environ.get("CONTRACT_PYTHON_PACKAGE", "")
    packages = (
        [configured]
        if configured
        else sorted(
            entry.name
            for entry in source.iterdir()
            if entry.is_dir() and (entry / "__init__.py").is_file()
        )
        if source.is_dir()
        else []
    )
    if len(packages) != 1:
        raise RuntimeError(f"Expected one SDK package under src, found {packages}; set package")
    sys.path.insert(0, str(source))
    module = importlib.import_module(packages[0])
    origin = Path(module.__file__ or "").resolve()
    if source.resolve() not in origin.parents:
        raise RuntimeError(f"SDK package imported from outside the repository: {origin}")
    return module


def exported_classes(module: types.ModuleType) -> dict[str, type]:
    names = getattr(module, "__all__", None) or [n for n in vars(module) if not n.startswith("_")]
    return {name: value for name in names if isinstance(value := getattr(module, name), type)}


def base_url_parameters(config_type: type) -> list[str]:
    return [n for n in inspect.signature(config_type).parameters if n.endswith("_base_url")]


def discover_config(classes: dict[str, type]) -> type:
    configured = os.environ.get("CONTRACT_PYTHON_CONFIG_CLASS", "")
    if configured:
        if configured not in classes:
            raise RuntimeError(f"SDK configuration class not exported: {configured}")
        return classes[configured]
    matches = []
    for name, value in classes.items():
        try:
            parameters = inspect.signature(value).parameters
        except (TypeError, ValueError):
            continue
        if "allowed_hosts" in parameters and base_url_parameters(value):
            matches.append(name)
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected one SDK configuration class, found {matches}; set config-class"
        )
    return classes[matches[0]]


def mock_base_urls(defaults: dict[str, str], port: int) -> dict[str, str]:
    overrides = json.loads(os.environ.get("CONTRACT_PYTHON_BASE_URLS") or "{}")
    if not isinstance(overrides, dict):
        raise RuntimeError("CONTRACT_PYTHON_BASE_URLS must be a JSON object of arguments to paths")
    urls = {}
    for name in [*defaults, *(n for n in overrides if n not in defaults)]:
        if name in overrides:
            path = overrides[name]
            if (
                not isinstance(path, str)
                or not path.startswith("/")
                or path.startswith("//")
                or re.search(r"[?#]", path)
            ):
                raise RuntimeError(f"Invalid mock base path: {name}")
        else:
            parsed = urlsplit(defaults[name])
            if (
                parsed.scheme not in ("http", "https")
                or not parsed.hostname
                or parsed.username
                or parsed.password
                or parsed.query
                or parsed.fragment
            ):
                raise RuntimeError(f"Invalid default base URL: {name}; configure base-urls")
            path = parsed.path
        urls[name] = f"http://127.0.0.1:{port}{path.rstrip('/')}"
    if not urls:
        raise RuntimeError("SDK configuration exposes no base URLs")
    return urls


def open_config(config_type: type, port: int) -> object:
    names = base_url_parameters(config_type)
    defaults = config_type()
    urls = mock_base_urls({name: getattr(defaults, name) for name in names}, port)
    config = config_type(allowed_hosts=["127.0.0.1"], **urls)
    setter = getattr(config, "set_access_token", None)
    if callable(setter):
        setter(TOKEN)
    else:
        config.access_token = TOKEN
    return config


def discover_facade(classes: dict[str, type], config_type: type, config: object) -> object:
    configured = os.environ.get("CONTRACT_PYTHON_CLIENT_CLASS", "")
    if configured:
        if configured not in classes:
            raise RuntimeError(f"SDK client class not exported: {configured}")
        return classes[configured](config)
    members = tuple(value for value in classes.values() if value is not config_type)
    matches = []
    for name, value in classes.items():
        if value is config_type or issubclass(value, BaseException):
            continue
        try:
            instance = value(config)
        except Exception:
            continue
        if any(isinstance(member, members) for member in vars(instance).values()):
            matches.append((name, instance))
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected one SDK facade class, found {[n for n, _ in matches]}; set client-class"
        )
    return matches[0][1]


def request_options_type(classes: dict[str, type]) -> type:
    name = os.environ.get("CONTRACT_PYTHON_REQUEST_OPTIONS_CLASS") or "RequestOptions"
    value = classes.get(name)
    if value is None or not callable(getattr(value, "add_header", None)):
        raise RuntimeError(f"SDK request options class with add_header not exported: {name}")
    return value


# The facade attribute is the generator's snake_cased API ID, which is the spec file stem.
def find_client(sdk: object, surface: str, method_name: str) -> object:
    name = python_method_name(surface)
    client = vars(sdk).get(name)
    if client is None or isinstance(client, (str, int, float)):
        raise RuntimeError(f"SDK facade has no client attribute {name} for {surface}")
    if not callable(getattr(client, method_name, None)):
        raise RuntimeError(f"SDK client {name} has no method {method_name}")
    return client


# --- REST ----------------------------------------------------------------------------------


def request_options(options_type: type, test_case: dict) -> object:
    options = options_type()
    options.add_header(CASE_HEADER, test_case["id"])
    return options


def undeclared_upload(test_case: dict) -> bool:
    """Mirrors the generator: a bodyless POST, PUT, or PATCH with Content-Length or
    Content-Range gets a binary body argument the spec leaves undeclared."""
    headers = {p["name"].lower() for p in test_case["parameters"] if p["in"] == "header"}
    return test_case["method"] in ("POST", "PUT", "PATCH") and bool(
        headers & {"content-length", "content-range"}
    )


def request_body(test_case: dict, hint: object) -> object:
    body = test_case["body"]
    media_type = test_case.get("requestMediaType")
    if not test_case["hasRequestBody"]:
        if concrete(hint) is bytes and undeclared_upload(test_case):
            return b""
        raise RuntimeError("SDK parameter not found in OpenAPI request: body")
    if media_type in ("multipart/form-data", "application/octet-stream"):
        return base64.b64decode(body["dataBase64"])
    if body is None:
        return None
    return kiota_model(body, hint)


def rest_arguments(
    method: typing.Callable[..., object], test_case: dict, options_type: type
) -> dict:
    """Every declared parameter binds to the SDK keyword the generator names it, so a wrapper that
    drops one fails. Content-Type, Accept, and Content-Language bind when the wrapper exposes
    them; an unexposed Content-Language travels in RequestOptions."""
    declared: dict[str, dict] = {}
    negotiation: dict[str, dict] = {}
    for parameter in test_case["parameters"]:
        target = negotiation if parameter["name"].lower() in NEGOTIATION else declared
        target[python_method_name(parameter["name"])] = parameter
    hints = type_hints(method)
    options = request_options(options_type, test_case)
    arguments: dict[str, object] = {}
    for name, signature in inspect.signature(method).parameters.items():
        if signature.kind in (signature.VAR_POSITIONAL, signature.VAR_KEYWORD):
            raise RuntimeError(f"Unsupported SDK parameter declaration: {name}")
        hint = hints.get(name, object)
        parameter = declared.pop(name, None) or negotiation.pop(name, None)
        if parameter is not None:
            arguments[name] = convert(parameter["value"], hint)
        elif name == "access_token":
            arguments[name] = None
        elif name == "request_options":
            arguments[name] = options
        elif name == "body":
            arguments[name] = request_body(test_case, hint)
        else:
            raise RuntimeError(f"SDK parameter not found in OpenAPI request: {name}")
    if declared:
        names = ", ".join(parameter["name"] for parameter in declared.values())
        raise RuntimeError(f"Unmapped spec parameters: {names}")
    if "request_options" not in arguments:
        raise RuntimeError(f"SDK method has no request_options: {method.__name__}")
    language = negotiation.get("content_language")
    if language is not None and language["value"] is not None:
        options.add_header(language["name"], str(language["value"]))
    return arguments


async def rest_result(sdk: object, test_case: dict, options_type: type) -> object:
    surface = test_case["id"].split(":", 1)[0]
    method_name = python_method_name(test_case["operationId"])
    method = getattr(find_client(sdk, surface, method_name), method_name)
    return await method(**rest_arguments(method, test_case, options_type))


# --- GraphQL -------------------------------------------------------------------------------


# Typed GraphQL methods are named after the operation file, as the generator names them.
async def graphql_result(sdk: object, test_case: dict, options_type: type) -> object:
    raw = test_case["invocation"] == "raw"
    stem = test_case.get("documentStem") or test_case["operationId"]
    method_name = "execute_raw_unsafe" if raw else python_method_name(stem)
    method = getattr(find_client(sdk, "graphql", method_name), method_name)
    options = request_options(options_type, test_case)
    variables = test_case["body"]["variables"]
    if raw:
        return await method(test_case["body"]["query"], variables, None, options)
    names = {python_method_name(name): name for name in test_case.get("variableNames", [])}
    hints = type_hints(method)
    parameters = inspect.signature(method).parameters
    for required in ("access_token", "request_options"):
        if required not in parameters:
            raise RuntimeError(f"SDK GraphQL method has no {required}: {method_name}")
    arguments: dict[str, object] = {}
    for name, signature in parameters.items():
        if name == "access_token":
            arguments[name] = None
        elif name == "request_options":
            arguments[name] = options
        elif name in names:
            variable = names.pop(name)
            if variable in variables:
                arguments[name] = graphql_input(variables[variable], hints.get(name, object))
            elif signature.default is signature.empty:
                raise RuntimeError(f"Missing GraphQL variable: {variable}")
        else:
            raise RuntimeError(f"Unmapped GraphQL parameter {name}: {method_name}")
    if names:
        raise RuntimeError(f"Unmapped GraphQL variables: {', '.join(names.values())}")
    result = await method(**arguments)
    if result is None:
        return None
    return result.model_dump(mode="json", by_alias=True).get(test_case["rootField"])


# --- Results -------------------------------------------------------------------------------


def error_chain(error: BaseException) -> list[BaseException]:
    chain: list[BaseException] = []
    pending: list[object] = [error]
    while pending:
        current = pending.pop(0)
        if not isinstance(current, BaseException) or any(current is seen for seen in chain):
            continue
        chain.append(current)
        # Explicit causes and wrapped arguments only: an implicit __context__ would credit a
        # status to an unrelated error raised while handling the API error.
        pending.extend([current.__cause__, *current.args])
    return chain


def error_result(error: BaseException) -> dict | None:
    """Status and decoded body of the first Kiota API error in the exception chain."""
    for current in error_chain(error):
        for name in ("response_status_code", "status_code"):
            status = getattr(current, name, None)
            if isinstance(status, int):
                parsable = callable(getattr(current, "get_field_deserializers", None))
                return {"status": status, "response": decoded(current) if parsable else None}
    return None


# Confines every SDK request to the mock origin and forbids redirects, so a wrapper that
# ignores its configured base URL fails instead of reaching a real host.
# Every case ID the SDK put on the wire, so a wrapper that drops RequestOptions fails.
SENT_CASE_IDS: list[str] = []


def confine_httpx(port: int) -> None:
    import httpx

    for name in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY"):
        os.environ.pop(name, None)
        os.environ.pop(name.lower(), None)

    def check(client: httpx.Client | httpx.AsyncClient, request: httpx.Request) -> None:
        url = request.url
        if (url.scheme, url.host, url.port) != ("http", "127.0.0.1", port):
            raise RuntimeError(f"SDK request outside the contract mock: {url}")
        select = getattr(client, "_transport_for_url", None)
        if select is not None and select(url) is not getattr(client, "_transport", None):
            raise RuntimeError(f"SDK request routed through a proxy or mount: {url}")
        SENT_CASE_IDS.append(request.headers.get(CASE_HEADER, ""))

    original_async = httpx.AsyncClient.send
    original_sync = httpx.Client.send

    async def send_async(
        self: httpx.AsyncClient, request: httpx.Request, **kwargs: object
    ) -> object:
        check(self, request)
        return await original_async(self, request, **{**kwargs, "follow_redirects": False})

    def send_sync(self: httpx.Client, request: httpx.Request, **kwargs: object) -> object:
        check(self, request)
        return original_sync(self, request, **{**kwargs, "follow_redirects": False})

    httpx.AsyncClient.send = send_async
    httpx.Client.send = send_sync


def require_case_header(test_case: dict) -> None:
    if test_case["id"] not in SENT_CASE_IDS:
        raise RuntimeError(f"SDK did not send RequestOptions header {CASE_HEADER}")


async def close(sdk: object) -> None:
    closer = getattr(sdk, "aclose", None) or getattr(sdk, "close", None)
    if callable(closer):
        result = closer()
        if inspect.isawaitable(result):
            await result


async def main() -> None:
    manifest = json.loads(Path(contract_path("CONTRACT_CASES")).read_text(encoding="utf-8"))
    port = manifest["port"]
    confine_httpx(port)
    classes = exported_classes(load_sdk(Path.cwd()))
    config_type = discover_config(classes)
    sdk = discover_facade(classes, config_type, open_config(config_type, port))
    options_type = request_options_type(classes)
    if "graphql" in vars(sdk) and not any(c.get("invocation") for c in manifest["cases"]):
        raise RuntimeError("SDK exposes a GraphQL client but no GraphQL cases were generated")
    results = []
    try:
        for test_case in manifest["cases"]:
            try:
                SENT_CASE_IDS.clear()
                response = (
                    await graphql_result(sdk, test_case, options_type)
                    if test_case.get("invocation")
                    else await rest_result(sdk, test_case, options_type)
                )
                require_case_header(test_case)
                results.append({"response": decoded(response)})
            except Exception as error:  # noqa: BLE001 - every failure is a case result
                result = error_result(error) if test_case.get("status", 0) >= 400 else None
                if result is not None and test_case["id"] not in SENT_CASE_IDS:
                    result = None
                if result is not None:
                    results.append(result)
                else:
                    results.append({"error": f"{type(error).__name__}: {error}"})
    finally:
        await close(sdk)
    Path(contract_path("CONTRACT_RESULTS")).write_text(json.dumps(results), encoding="utf-8")


if __name__ == "__main__":
    asyncio.run(main())
