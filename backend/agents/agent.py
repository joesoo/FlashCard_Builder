import ollama

from config import Config

client = ollama.Client(host=Config.OLLAMA_BASE_URL)


def chat(prompt: str, model: str | None = None) -> str:
    response = client.chat(
        model=model or Config.OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]
