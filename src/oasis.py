from agent import Agent
from llm import LLM
from embeddingModel import EmbeddingModel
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
memory = RAGMemory(embedding_model, [
    "绿洲最喜欢观赏鱼，特别是锦鲤。",
    "锦鲤是金黄色的",
    "绿洲最喜欢大型观赏鱼",
    "绿洲最爱吃牛肉",
    "绿洲不喜欢喝酒，但喜欢喝茶"
])


class Oasis:
    def __init__(self) -> None:
        llm = llmInstance
        # self.agent = Agent(llm, memory)
        # RAG
        self.agent = Agent(llm, memory)


oasis = Oasis()

# print(oasis.agent.run("我是绿洲，正在学习 Agent 开发。"))
# print(oasis.agent.run("我是谁？"))
# print(oasis.agent.run("1+1=?"))
# print(oasis.agent.run("1+2=?"))
# print(oasis.agent.run("1+3=?"))

# print(oasis.agent.run("锦鲤是什么颜色的？"))
print(oasis.agent.run("牛肉"))
print(memory.get_message())
