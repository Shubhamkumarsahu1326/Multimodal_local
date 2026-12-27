import requests
from config import OLLAMA_CHAT_URL, NUM_CTX

def generate_reply(model_name: str, context_messages: list[dict]) -> str:
    """Sends formatted messages to the local LLM backend and returns text."""
    payload = {
        "model": model_name,
        "messages": context_messages,
        "stream": False,
        "options": {"num_ctx": NUM_CTX}
    }
    try:
        res = requests.post(OLLAMA_CHAT_URL, json=payload, timeout=90)
        data = res.json()
        if "error" in data:
            return f"LLM Error: {data['error']}"
        return data.get("message", {}).get("content", "").strip()
    except Exception as e:
        return f"Connection Error: {e}"
