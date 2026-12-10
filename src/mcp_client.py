from tool import Tools
import sys
import asyncio
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters

from pathlib import Path

SERVER_PATH = str(Path(__file__).resolve().parent / "mcp_server.py")


class MCPTools(Tools):
    def __init__(self):
        super().__init__()
        self._load_mcp_tools()

    def _get_server_params(self):
        return StdioServerParameters(command=sys.executable, args=[SERVER_PATH])

    # 加载 mcp 工具
    # 1. 链接到 mcp 服务器
    # 2. 获取工具列表
    # 3. 添加工具到工具集
    def _load_mcp_tools(self):
        async def fetch():
            async with stdio_client(self._get_server_params(), errlog=None) as (
                reader,
                writer,
            ):
                async with ClientSession(reader, writer) as session:
                    await session.initialize()
                    tools = await session.list_tools()
                    return tools.tools

        # 获取工具列表
        mcp_tools = asyncio.run(fetch())
        # 添加工具到工具集
        for tool in mcp_tools:
            self.add_tool(
                tool.name,
                self._make_tool_caller(tool.name),
                tool.description or "",
            )

    # 创建工具调用器
    # 1. 创建一个工具调用器
    # 2. 调用工具
    # 3. 返回结果
    def _make_tool_caller(self, name: str):
        def caller(**args):
            return asyncio.run(self._call_tool(name, args))

        return caller

    # 调用工具
    # 1. 链接到 mcp 服务器
    # 2. 调用工具
    # 3. 返回结果
    async def _call_tool(self, name: str, args: dict) -> str:
        async with stdio_client(self._get_server_params(), errlog=None) as (
            reader,
            writer,
        ):
            async with ClientSession(reader, writer) as session:
                await session.initialize()
                result = await session.call_tool(name, args)
                return result.content[0].text
