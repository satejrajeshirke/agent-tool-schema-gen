"""Generates JSON Schema from Python function signatures."""

from __future__ import annotations

import inspect
from typing import Any, Callable, Dict


TYPE_MAP = {str: "string", int: "integer", float: "number", bool: "boolean"}


def function_to_schema(fn: Callable[..., Any]) -> Dict[str, Any]:
    sig = inspect.signature(fn)
    props: Dict[str, Dict[str, str]] = {}
    required = []
    for name, param in sig.parameters.items():
        props[name] = {"type": TYPE_MAP.get(param.annotation, "string")}
        if param.default is inspect.Parameter.empty:
            required.append(name)
    return {"name": fn.__name__, "parameters": {"type": "object", "properties": props, "required": required}}
