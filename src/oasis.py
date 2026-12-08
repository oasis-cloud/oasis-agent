from agent import Agent
from llm import LLM


class Oasis:
    def __init__(self) -> None:
        llm = LLM(
            model="modelscope.cn/zenbit/Qwen3.5-9B-Q4_K-GGUF:latest",
            base_url="http://localhost:11434/v1",
        )
        self.agent = Agent(llm)


oasis = Oasis()

print(oasis.agent.run("2+2=?"))
