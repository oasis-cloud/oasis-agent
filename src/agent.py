from llm import LLM
from trajectory import Trajectory
from memory import Memory


class Agent:
    def __init__(self, llm: LLM, memory: Memory) -> None:
        self.llm = llm
        self.memory = memory
        self.tools = None
        self.planner = None

        self.trajectory = Trajectory()

    def run(self, query: str) -> None:
        # 开始记录日志
        self.trajectory.initialize(query)
        # 添加到记忆
        self.memory.add("user", query, None)
        return self._step(query)

    def _step(self, query: str) -> str:
        response = self.llm.generate(self.memory.get_message())
        # 添加到日志
        self.trajectory.add(response, None)
        # 添加到记忆
        self.memory.add("assistant", response.content, None)
        return response
        # return response.content

    # 执行 function call
    def _execute_action(self, action: str) -> str | None:
        return f"Executed action: {action}"
