from datetime import datetime
from pathlib import Path

LOG_DIR = Path.home() / ".local" / "share" / "venom-os-tools"
LOG_FILE = LOG_DIR / "activity.log"

def log_event(message):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_FILE.open("a", encoding="utf-8") as stream:
        stream.write(f"[{stamp}] {message}\n")
