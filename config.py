OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
AVAILABLE_MODELS = ["qwen2.5vl:3b", "moondream"]
DEFAULT_MODEL = "qwen2.5vl:3b"

# Memory & VRAM guardrails (tuned for 6GB VRAM + 6GB RAM)
NUM_CTX = 2048
MAX_HISTORY_MESSAGES = 6
WHISPER_MODEL_SIZE = "tiny"

SYSTEM_PROMPT = (
    "You are a helpful, concise local AI assistant. "
    "Keep answers clear and brief."
)
