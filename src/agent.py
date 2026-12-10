from llm import LLM, Response
from trajectory import Trajectory
from memory import Memory
from tool import Tools


class Agent:
    def __init__(self, llm: LLM, memory: Memory, tools: Tools) -> None:
        self.llm = llm
        self.memory = memory
        self.tools = tools
        self.planner = None

        self.trajectory = Trajectory()

        # 添加系统提示词, 用于指导工具的使用
        system_prompt = self.tools.prompt
        self.memory.add("system", system_prompt, None)

    def run(self, query: str) -> None:
        # 开始记录日志
        self.trajectory.initialize(query)
        # 添加到记忆
        print(f"user: {query}")
        self.memory.add("user", query, None)
        return self._step(query)

    def _step(self, query: str) -> str:
        print(f"tools: {self.tools.schemas}")
        # 注册的工具进入上下文, 并生成响应
        response = self.llm.generate(self.memory.get_message(), self.tools.schemas)
        print(f"response: {response}")
        # 添加到记忆
        self.memory.add("assistant", response.content, response.tool_call)
        # 解析 tool
        response = self.tools.parse(response)
        # 是否有需要调用的工具
        if self.tools.is_done(response):
            # 添加到日志
            self.trajectory.add(response, None)
            return response.content

        # 执行工具
        return self._execute_action(response)

    # 执行 function call
    def _execute_action(self, response: Response) -> str | None:
        result = self.tools.execute(response)
        # 调用工具方法，进行格式化
        role, observation = self.tools.observation(result)
        # 添加到记忆上下文
        self.memory.add(role, observation, None)
        # 添加到轨迹日志
        self.trajectory.add(response, observation)

        return observation
