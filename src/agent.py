from llm import LLM
from trajectory import Trajectory


class Agent:
    def __init__(self, llm: LLM) -> None:
        self.llm = llm
        self.memory = None
        self.tools = None
        self.planner = None

        self.trajectory = Trajectory()

    def run(self, query: str) -> None:
        # 开始记录日志
        self.trajectory.initialize(query)
        return self._step(query)

    def _step(self, query: str) -> str:
        messages = [
            {
                "role": "user",
                "content": query,
            }
        ]
        response = self.llm.generate(messages)
        # 添加到日志
        self.trajectory.add(response, None)
        return response.content

    # 执行 function call
    def _execute_action(self, action: str) -> str | None:
        return f"Executed action: {action}"
