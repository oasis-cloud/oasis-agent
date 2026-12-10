import json
from llm import Response
from tool import Tools
from tool_to_schema import tool_to_schema


# tool_schema = {
#     "type": "function",
#     "function": {
#         "name": "multiply",
#         "description": "Multiply two numbers",
#         "parameters": {
#             "type": "object",
#             "properties": {
#                 "a": {"type": "number", "description": "first number"},
#                 "b": {"type": "number", "description": "second number"},
#             },
#             "required": ["a", "b"],
#         },
#     },
# }


class NativeTools(Tools):
    @property
    def schemas(self) -> list[dict]:
        return [tool_to_schema(tool["func"]) for tool in self.registry.values()]

    @property
    def prompt(self) -> str:
        return ""

    # response: Response(content='', reasoning=None, tool_call={'id': 'call_aehxx7n7', 'index': 0, 'type': 'function',
    # 'function': {'name': 'get_weather', 'arguments': '{}'}},
    # metadata={'model': 'modelscope.cn/zenbit/Qwen3.5-9B-Q4_K-GGUF:latest', 'prompt_tokens': 166, 'completion_tokens': 17})
    def parse(self, response: Response) -> Response:
        print("response:", response.tool_call)
        if not response.tool_call:
            return response

        args = response.tool_call["function"]["arguments"]
        print("args:", args)
        if isinstance(args, str):
            args = json.loads(args)
        tool_call = {
            "tool": response.tool_call["function"]["name"],
            "args": args,
        }
        return Response(
            content=response.content,
            reasoning=response.reasoning,
            tool_call=tool_call,
            metadata=response.metadata,
        )

    def observation(self, result: str) -> tuple[str, str]:
        return "tool", str(result)

    def is_done(self, response: Response) -> bool:
        return not response.tool_call
