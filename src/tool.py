import json
import asyncio
from llm import Response
from typing import Callable


class Tools:
    def __init__(self, requires_approval: list[str] = []):
        self.registry = {}
        self.requires_approval = requires_approval

    def observation(self, result: str) -> tuple[str, str]:
        return "user", f"Observation: {result}"

    def is_done(self, response: Response) -> bool:
        if not response.tool_call:
            return True
        if response.tool_call["tool"] == "final_answer":
            response.content = response.tool_call["args"]
            return True
        return False

    def parse(self, response: Response) -> Response:
        text = response.content

        if '"tool":' in text or '"tool:"' in text:
            start, end = text.find("{"), text.rfind("}") + 1
            tool_call = json.loads(text[start:end])

            return Response(
                content=response.content,
                reasoning=response.reasoning,
                tool_call=tool_call,
            )
        return response

    def execute(self, response: Response):
        tool_call = response.tool_call
        name, args = tool_call["tool"], tool_call["args"]

        if name not in self.registry and name in self.requires_approval:
            # 需要用户确认
            response = input(f"请确认是否使用工具 {name}？(y/n): ")
            # 用户拒绝后，返回
            if response not in ("y", "yse"):
                return f"工具 {name} 被拒绝使用"
        # 工具没有注册
        if name not in self.registry:
            return f"工具 {name} 不存在"
        print("call_tools:", name, args)
        func = self.registry[name]["func"]
        return func(**args)

    def add_tool(self, name: str, func: Callable, description: str):
        self.registry[name] = {
            "func": func,
            "description": description,
        }

    @property
    def descriptions(self) -> str:
        return "\n".join(
            f"`{tool}`:{self.registry[tool]['description']}" for tool in self.registry
        )

    @property
    def prompt(self) -> str:
        return f"""
        # 工具

        如果需要，你仅能使用下面工具完成任务：

        {self.descriptions}

        使用工具并以 JSON 进行响应：
        {{"tool": "name", "args":{{"param": "value"}}}}
        """

    @property
    def schemas(self) -> None:
        return [
            {"name": name, "description": info["description"]}
            for name, info in self.registry.items()
        ]


# tools = Tools()


# def search(query: str) -> str:
#     return f"搜索结果: {query}"


# tools.add_tool("search", search, "搜索网络")

# print(tools.prompt)


# def multiply(a: str, b: str) -> str:
#     return f"The product of {a} and {b} is {float(a) * float(b)}"


# tools.add_tool("multiply", multiply, "Multiplies two numbers: multiply(a: str, b: str)")
# # Fake LLM response
# response = Response(content='{"tool": "multiply", "args": {"a": "3.1", "b": "6.5"} }')
# # Parse into a tool call
# response = tools.parse(response)
# # Execute the tool
# print(tools.execute(response))
