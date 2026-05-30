
import json
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / "data"
PROGRESS = DATA / "progress.json"

def load_progress():
    try:
        return json.load(open(PROGRESS, "r", encoding="utf-8"))
    except Exception:
        return {}

def save_progress(progress):
    json.dump(progress, open(PROGRESS, "w", encoding="utf-8"), indent=2)

def mark_complete(username, item):
    progress = load_progress()
    progress.setdefault(username, [])
    if item not in progress[username]:
        progress[username].append(item)
    save_progress(progress)
    return progress[username]

def get_completed(username):
    return load_progress().get(username, [])
