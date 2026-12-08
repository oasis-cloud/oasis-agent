from dataclasses import dataclass


@dataclass
class Response:
    content: str = ""
    reasoning: str | None = None
    tool_call: dict | None = None
    metadata: dict | None = None


@dataclass
class Step:
    thought: str = ""
    action: dict | None = None
    observation: str = ""
    answer: str | None = None
    metadata: dict | None = None


class Trajectory:
    def __init__(self) -> None:
        self.runs: list[dict] = []

    def initialize(self, query: str) -> None:
        # 注册新的运行
        self.runs.append(
            {
                "query": query,
                "steps": [],
            }
        )

    def add(self, response: Response, observation: str | None) -> None:
        step = Step(
            thought=response.reasoning,
            metadata=response.metadata,
        )

        if observation is not None:
            step.action = response.tool_call
            step.observation = observation
        else:
            step.answer = response.content

        self.runs[-1]["steps"].append(step)
