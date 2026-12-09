from agent import Agent
from llm import LLM

# from memory import Memory
# from memory import TrimMemory
from memory import SummaryMemory

llmInstance = LLM(
    model="modelscope.cn/zenbit/Qwen3.5-9B-Q4_K-GGUF:latest",
    base_url="http://localhost:11434/v1",
    think=False,
)
memory = SummaryMemory(llmInstance)


class Oasis:
    def __init__(self) -> None:
        llm = llmInstance
        self.agent = Agent(llm, memory)


oasis = Oasis()

print(oasis.agent.run("我是绿洲，正在学习 Agent 开发。"))
print(oasis.agent.run("我是谁？"))
print(oasis.agent.run("1+1=?"))
print(oasis.agent.run("1+2=?"))
print(oasis.agent.run("1+3=?"))
print(memory.get_message())
