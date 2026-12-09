import json
import urllib.request

class EmbeddingModel:
    def __init__(
        self,
        model:str,
        base_url:str = "http://localhost:11434/v1"
    ):
        self.model = model
        self.base_url = base_url
    
    def embed(self, text: str) -> list[float]:
        request = urllib.request.Request(
            f"{self.base_url}/embeddings",
            data = json.dumps({
                "model": self.model,
                "input": text
            }).encode(),
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json"
            }
        )
        with urllib.request.urlopen(request) as resp:
            response = json.loads(resp.read().decode())
            return response["data"][0]["embedding"]

embedding_model = EmbeddingModel(
    "qwen3-embedding:0.6b-fp16",
)

embedding = embedding_model.embed("我喜欢苹果")
embedding_2 = embedding_model.embed("狗在吃骨头")
embedding_3 = embedding_model.embed("苹果是红色的")

dot_ab = sum(a * b for a, b in zip(embedding, embedding_2))
norm_a = sum(x * x for x in embedding) ** 0.5
norm_b = sum(x * x for x in embedding_2) ** 0.5
similarity = dot_ab / (norm_a * norm_b)

dot_ac = sum(a * c for a, c in zip(embedding, embedding_3))
norm_a = sum(x * x for x in embedding) ** 0.5
norm_c = sum(x * x for x in embedding_3) ** 0.5
similarity_ac = dot_ac / (norm_a * norm_c)

print(f"相似度: {similarity}")
print(f"相似度: {similarity_ac}")