from llm import LLM


class Memory:
    def __init__(self):
        self.messages = []

    def add(self, role: str, content: str, tool_call: dict) -> None:
        message = {
            "role": role,
            "content": content,
        }
        if tool_call:
            message["tool_calls"] = [tool_call]

        self.messages.append(message)

    def get_message(self) -> list[dict]:
        return self.messages


# 裁剪记忆，保留系统提示词和最近 2 轮对话
class TrimMemory(Memory):
    def add(self, role: str, content: str, tool_call: dict) -> None:
        super().add(role, content, tool_call)

        # 保留系统提示词
        system = [message for message in self.memory if message["role"] == "system"]
        # 保留对话轮次
        turns = [
            message
            for message in self.memory
            if message["role"] in ["user", "assistant"]
        ]
        # 保留最近 2 轮对话，共 4 条消息
        self.messages = system + turns[-4:]


# 总结记忆
class SummaryMemory(Memory):
    def __init__(self, llm: LLM):
        super().__init__()
        self.llm = llm

    def add(self, role: str, content: str, tool_call: dict) -> None:
        super().add(role, content, tool_call)

        # 总结对话
        if role == "assistant":
            summary = ""
            conversation = ""

            for message in self.messages:
                if message["role"] == "system":
                    summary = message["content"]
                else:
                    conversation += f"{message['role']}: {message['content']}\n"
            prompt = f"""
            You are a helpful assistant that summarizes conversations.
            Here is the conversation:
            {conversation}
            Here is the summary:
            {summary}
            """
            response = self.llm.generate([{"role": "user", "content": prompt}])
            self.messages.append({"role": "system", "content": response.content})
