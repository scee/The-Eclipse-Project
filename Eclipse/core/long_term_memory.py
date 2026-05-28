import json
from pathlib import Path

MEMORY_FILE = Path("data/memory.json")


def load_long_term_memory() -> dict:
    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def format_long_term_memory() -> str:
    memory = load_long_term_memory()

    if not memory:
        return ""

    lines = ["Known long-term context about the user/project:"]

    for key, value in memory.items():
        lines.append(f"- {key}: {value}")

    return "\n".join(lines)