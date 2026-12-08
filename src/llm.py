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

    def generate(self, messages: list[dict], tools: list) -> Response:
        body = {
            "model": self.model,
            "messages": messages,
        }
        return Response()
