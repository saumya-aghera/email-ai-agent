import json
from app.memory.schema import AgentMemory
from pathlib import Path

MEMORY_FILE = Path("data/agent_memory.json")

def load_memory():
    if not MEMORY_FILE.exists():
        return []
    return json.loads(MEMORY_FILE.read_text())

def save_memory(memory):
    MEMORY_FILE.write_text(json.dumps(memory, indent=2, default=str))

def add_memory(entry: AgentMemory):
    memory = load_memory()
    memory.append(entry.dict())
    save_memory(memory)