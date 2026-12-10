from agent import Agent
from llm import LLM
from pathlib import Path
import urllib.request

# from tool import Tools
# from native_tools import NativeTools
# from mcp_client import MCPTools
from skills import Skills
from embeddingModel import EmbeddingModel
from print_json import print_json

# from memory import Memory
# from memory import TrimMemory
# from memory import SummaryMemory
from memory import RAGMemory

llmInstance = LLM(
    model="modelscope.cn/zenbit/Qwen3.5-9B-Q4_K-GGUF:latest",
    base_url="http://localhost:11434/v1",
    think=False,
)
# RAG model
embedding_model = EmbeddingModel(
    model="qwen3-embedding:0.6b-fp16",
    base_url="http://localhost:11434/v1",
)
memory = RAGMemory(
    embedding_model,
    [
        # "绿洲最喜欢观赏鱼，特别是锦鲤。",
        # "锦鲤是金黄色的",
        # "绿洲最喜欢大型观赏鱼",
        # "绿洲最爱吃牛肉",
        # "绿洲不喜欢喝酒，但喜欢喝茶",
    ],
)


def get_weather() -> str:
    return f"天气信息：晴天"


def get_time() -> str:
    return f"时间信息：2026-12-10 10:00:00"


# tools = Tools()
# tools.add_tool(
#     "get_weather",
#     get_weather,
#     "获取天气信息",
# )

# tools.add_tool(
#     "get_time",
#     get_time,
#     "获取时间信息",
# )
# tools = NativeTools()
# tools.add_tool(
#     "get_weather",
#     get_weather,
#     "获取天气信息",
# )

# tools.add_tool(
#     "get_time",
#     get_time,
#     "获取时间信息",
# )

# tools = MCPTools()


def read_markdown(path: str) -> str:
    return urllib.request.urlopen(path).read().decode()


# Tools and Skills
tools = Skills()
file_analyzer_path = Path(__file__).parent / "skills" / "file_analyzer"
tools.add_skill(file_analyzer_path)
tools.add_tool("read_markdown", read_markdown, "读取 markdown 文件")


class Oasis:
    def __init__(self) -> None:
        llm = llmInstance
        # self.agent = Agent(llm, memory)
        # RAG
        self.agent = Agent(llm, memory, tools)


oasis = Oasis()
# 测试上下文压缩
# print(oasis.agent.run("我是绿洲，正在学习 Agent 开发。"))
# print(oasis.agent.run("我是谁？"))
# print(oasis.agent.run("1+1=?"))
# print(oasis.agent.run("1+2=?"))
# print(oasis.agent.run("1+3=?"))

# 这里测试 RAG 功能
# print(oasis.agent.run("锦鲤是什么颜色的？"))
# print(oasis.agent.run("牛肉"))
# print(memory.get_message())

# 这里测试 function_calling 功能，
# print_json(oasis.agent.run("今天天气怎么样？"))

# skill 和 tool 测试
query = "使用 file_analyzer 技能总结 https://github.com/oasis-cloud/mujoco-wasm-ik/blob/main/README.md"
print_json(oasis.agent.run(query))

# 输出现消息记录
print_json(memory.get_message())
