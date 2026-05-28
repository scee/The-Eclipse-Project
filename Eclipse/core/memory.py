import json
from pathlib import Path

MEMORY_FILE = Path("data/conversation_history.json")

def load_memory():
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []

def save_memory(messages):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4)


def should_save_message(content: str) -> bool:
    blocked_words = [
        "system prompt",
        "prompt",
        "personality",
        "overexplain",
        "hallucination",
        "alucinação",
        "debug",
        "log it",
        "/clear"
    ]

    lowered = content.lower()

    return not any(word in lowered for word in blocked_words)