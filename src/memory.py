from llm import LLM
from embeddingModel import EmbeddingModel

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

class RAGMemory(Memory):
    def __init__(self, embedding_model: EmbeddingModel, documents: list[str]):
        super().__init__()
        self.embedding_model = embedding_model
        self.documents = documents
        self.embeddings = [embedding_model.embed(doc) for doc in documents]

    def add(self, role:str, content: str, tool_call: dict) -> None:
        # 从 embeddings 获取相关文本，组织query，并加到记忆中
        if role == "user":
            context = "\n".join(self.search(content))
            content =  f"""Context: {context}\n Question: {content}"""
            
        super().add(role, content, tool_call)

    def search(self, query: str) -> list[str]:
        # 查询文本向量化
        query_embedding = self.embedding_model.embed(query)
        # 计算相似度得分
        scores = [self._cosine(query_embedding, embedding) for embedding in self.embeddings]
        # 根据相似度得分排序，返回 top-k 个相似的文档，目前返回 3个
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        return [self.documents[i] for i in ranked[:3]]

    def _cosine(self, a: list[float], b: list[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm = (sum(x * x for x in a) ** 0.5 * sum(x * x for x in b) ** 0.5)
        return dot / norm
        