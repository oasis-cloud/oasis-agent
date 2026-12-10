import json
import urllib.request

messages = [{"role": "user", "content": "What is 5.1 times 7.3?"}]

tool_schema = {
    "type": "function",
    "function": {
        "name": "multiply",
        "description": "Multiply two numbers",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number", "description": "first number"},
                "b": {"type": "number", "description": "second number"},
            },
            "required": ["a", "b"],
        },
    },
}

body = {
    "model": "modelscope.cn/zenbit/Qwen3.5-9B-Q4_K-GGUF:latest",  # 确认本机 ollama list 里有这个模型
    "messages": messages,
    "stream": False,
    "tools": [tool_schema],
    "think": False,
}

print("body:", json.dumps(body))

request = urllib.request.Request(
    "http://localhost:11434/v1/chat/completions",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json"},
)

with urllib.request.urlopen(request) as response:
    response = json.loads(response.read())
    print(response)
