from datetime import datetime
from pathlib import Path

LOG_DIR = Path("data/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / f"conversation_{datetime.now().strftime('%Y-%m-%d')}.txt"

def log_message(role: str, content: str):
    timestamp = datetime.now().strftime("%H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {role}: {content}\n")