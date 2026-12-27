from config import SYSTEM_PROMPT, MAX_HISTORY_MESSAGES

class ChatMemory:
    def __init__(self):
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def add_user_message(self, text: str, image_b64: str | None = None, image_bytes: bytes | None = None):
        self.messages.append({
            "role": "user",
            "content": text,
            "images": [image_b64] if image_b64 else [],
            "image_preview": image_bytes
        })

    def add_assistant_message(self, text: str):
        self.messages.append({"role": "assistant", "content": text})

    def get_context_payload(self) -> list[dict]:
        """Returns system prompt + sliding window of recent turns formatted for Ollama."""
        system_msg = self.messages[0]
        recent = self.messages[1:][-MAX_HISTORY_MESSAGES:]
        
        payload = [{"role": system_msg["role"], "content": system_msg["content"]}]
        for msg in recent:
            entry = {"role": msg["role"], "content": msg["content"]}
            if msg.get("images"):
                entry["images"] = msg["images"]
            payload.append(entry)
        return payload

    def clear(self):
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
