import json
from pathlib import Path

MEMORY_FILE = Path("memory.json")

def load_memory():
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text())
    return []

def save_entry(entry):
    memory = load_memory()
    memory.append(entry)
    MEMORY_FILE.write_text(json.dumps(memory, indent=2))

def load_recent(n=5):
    memory = load_memory()
    return memory[-n:]
