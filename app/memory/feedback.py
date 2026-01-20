
from app.memory.store import load_memory, save_memory


def add_feedback(email_id: str, feedback: str):
    memory = load_memory()
    for entry in memory:
        if entry["email_id"] == email_id:
            entry["feedback"] = feedback
            break
    save_memory(memory)