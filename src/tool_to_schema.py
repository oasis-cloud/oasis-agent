import inspect

from typing import Callable

TYPE_MAP = {
    str: "string",
    int: "integer",
    float: "number",
    bool: "boolean",
    list: "array",
    dict: "object",
    None: "null",
}


def tool_to_schema(tool: Callable) -> dict:
    signature = inspect.signature(tool)

    properties = {}
    required = []

    for name, parameter in signature.parameters.items():
        properties[name] = {
            "type": TYPE_MAP[parameter.annotation],
        }
        if parameter.default is inspect.Parameter.empty:
            required.append(name)

    schema = {
        "type": "function",
        "function": {
            "name": tool.__name__,
            "description": inspect.getdoc(tool),
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": required,
            },
        },
    }
    return schema


# # 搜索工具
# def search_tool(name: str) -> str:
#     return "search_tool"


# search_tool.__doc__ = "搜索工具"
# search_tool.__name__ = "search_tool"

# print(tool_to_schema(search_tool))
