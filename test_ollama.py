import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "qwen3:8b",
    "prompt": "Explain what RAG is in two sentences.",
    "stream": False
}

response = requests.post(url, json=data)

result = response.json()

print(result["response"])
