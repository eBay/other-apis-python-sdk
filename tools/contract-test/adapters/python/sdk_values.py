"""Converts contract fixture values to SDK argument types and SDK results back to JSON."""

from __future__ import annotations

import ast
import enum
import importlib
import importlib.util
import inspect
import json
import re
import sys
import types
import typing

UNION_TYPES = (typing.Union, getattr(types, "UnionType", typing.Union))
UTC_TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?\+00:00$")


def key(name: object) -> str:
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


# --- Arguments -----------------------------------------------------------------------

_TYPE_CHECKING_NAMES: dict[str, dict[str, object]] = {}


def type_checking_names(module: types.ModuleType) -> dict[str, object]:
    """Imports guarded by ``if TYPE_CHECKING:``, which annotations may reference."""
    cached = _TYPE_CHECKING_NAMES.get(module.__name__)
    if cached is not None:
        return cached
    names: dict[str, object] = {}
    tree = ast.parse(inspect.getsource(module))
    for node in tree.body:
        if not (isinstance(node, ast.If) and ast.unparse(node.test).endswith("TYPE_CHECKING")):
            continue
        for statement in node.body:
            if not isinstance(statement, ast.ImportFrom):
                continue
            target = importlib.util.resolve_name(
                "." * statement.level + (statement.module or ""), module.__package__
            )
            imported = importlib.import_module(target)
            for alias in statement.names:
                names[alias.asname or alias.name] = getattr(imported, alias.name)
    _TYPE_CHECKING_NAMES[module.__name__] = names
    return names


def type_hints(function: typing.Callable[..., object]) -> dict[str, object]:
    module = sys.modules[function.__module__]
    namespace = {**vars(module), **type_checking_names(module)}
    return typing.get_type_hints(function, globalns=namespace)


def concrete(hint: object) -> object:
    """Drops None and sentinel types from Optional and Union hints."""
    if typing.get_origin(hint) in UNION_TYPES:
        options = [
            arg
            for arg in typing.get_args(hint)
            if arg is not type(None) and getattr(arg, "__name__", "") != "UnsetType"
        ]
        if len(options) == 1:
            return concrete(options[0])
        return typing.Union[tuple(options)]
    return hint


def convert(value: object, hint: object) -> object:
    if value is None:
        return None
    target = concrete(hint)
    origin = typing.get_origin(target)
    if origin in (list, typing.List):
        (item,) = typing.get_args(target) or (object,)
        values = value if isinstance(value, list) else [value]
        return [convert(element, item) for element in values]
    if isinstance(target, type) and issubclass(target, enum.Enum):
        for member in target:
            if key(member.value) == key(value) or key(member.name) == key(value):
                return member
        raise RuntimeError(f"No {target.__name__} member for {value!r}")
    if target is bool:
        return value if isinstance(value, bool) else str(value).lower() == "true"
    if target in (int, float):
        return target(value)
    if target is str:
        return value if isinstance(value, str) else json.dumps(value)
    return value


def without_additional_data(value: object, seen: set[int] | None = None) -> object:
    """Clears Kiota's catch-all for undeclared keys, so only typed fields round-trip and a
    model that loses a declared property fails instead of echoing the fixture."""
    seen = set() if seen is None else seen
    if id(value) in seen or isinstance(value, (str, bytes, int, float, bool, type(None))):
        return value
    seen.add(id(value))
    if isinstance(value, (list, tuple)):
        for item in value:
            without_additional_data(item, seen)
    elif callable(getattr(value, "get_field_deserializers", None)):
        if isinstance(getattr(value, "additional_data", None), dict):
            value.additional_data = {}
        for item in vars(value).values():
            without_additional_data(item, seen)
    return value


def kiota_model(body: object, hint: object) -> object:
    from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory

    target = concrete(hint)
    node = JsonParseNodeFactory().get_root_parse_node("application/json", json.dumps(body).encode())
    if typing.get_origin(target) in (list, typing.List):
        (item,) = typing.get_args(target)
        return without_additional_data(node.get_collection_of_object_values(item))
    if isinstance(target, type) and callable(
        getattr(target, "create_from_discriminator_value", None)
    ):
        return without_additional_data(node.get_object_value(target))
    if target in (object, dict) or typing.get_origin(target) is dict:
        return body
    raise RuntimeError(f"Unsupported SDK body type {target}")


def graphql_input(value: object, hint: object) -> object:
    from pydantic import TypeAdapter

    return TypeAdapter(concrete(hint)).validate_python(value)


# --- Results -------------------------------------------------------------------------------


# Kiota writes UTC timestamps as +00:00; the fixtures use Z.
def normalize(value: object) -> object:
    if isinstance(value, dict):
        return {name: normalize(item) for name, item in value.items()}
    if isinstance(value, list):
        return [normalize(item) for item in value]
    if isinstance(value, str) and UTC_TIMESTAMP.match(value):
        return value[: -len("+00:00")] + "Z"
    return value


def decoded(value: object) -> object:
    """Reports what the SDK decoded; binary payloads are not compared."""
    if value is None or isinstance(value, (bytes, bytearray, memoryview)):
        return None
    if isinstance(value, list):
        return [decoded(item) for item in value]
    if callable(getattr(value, "get_field_deserializers", None)):
        from kiota_serialization_json.json_serialization_writer import JsonSerializationWriter

        # Typed fields only: Kiota keeps undeclared response keys in additional_data, which would
        # echo the fixture back even when a declared property no longer decodes.
        class TypedFieldsWriter(JsonSerializationWriter):
            def write_additional_data_value(self, value: dict) -> None:
                pass

        writer = TypedFieldsWriter()
        writer.write_object_value(None, value)
        return normalize(json.loads(writer.get_serialized_content()))
    return value
