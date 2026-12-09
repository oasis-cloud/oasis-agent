import json
import urllib.request
from dataclasses import dataclass


@dataclass
class Response:
    content: str = ""
    reasoning: str | None = None
    tool_call: dict | None = None
    metadata: dict | None = None


class LLM:
    def __init__(
        self, model: str, base_url: str, api_key: str = "no_key", think: bool = False
    ):
        self.model: str = model
        self.base_url: str = "http://localhost:11434/v1"
        self.api_key: str = api_key
        self.think: bool = think

    # 这里负责调用模型
    def generate(self, messages: list[dict], tools: list | None = None) -> Response:
        body = {
            "model": self.model,
            "messages": messages,
            "think": self.think,
        }
        if tools:
            body["tools"] = tools
        if not self.think:
            body["reasoning_effort"] = "none"

        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(body).encode(),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
        )
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read().decode())

        message = data["choices"][0]["message"]
        tool_calls = message.get("tool_calls")
        tool_call = tool_calls[0] if tool_calls else None

        metadata = {
            "model": self.model,
            # 提示词的 token 数量
            "prompt_tokens": data["usage"]["prompt_tokens"],
            # 完成词的 token 数量
            "completion_tokens": data["usage"]["completion_tokens"],
        }
        return Response(
            content=message["content"],
            reasoning=message.get("reasoning"),
            tool_call=tool_call,
            metadata=metadata,
        )
