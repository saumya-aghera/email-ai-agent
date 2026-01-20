from app.memory.store import load_memory

SECONDS_PER_EMAIL = 30  # conservative estimate

def compute_metrics():
    memory = load_memory()
    total = len(memory)

    if total == 0:
        return {
            "total_emails": 0,
            "deleted_percentage": 0,
            "false_positive_rate": 0,
            "time_saved_minutes": 0
        }

    deleted = [m for m in memory if m["action"] == "delete"]
    false_positives = [
        m for m in deleted if m.get("feedback") == "wrong"
    ]

    return {
        "total_emails": total,
        "deleted_percentage": round(len(deleted) / total * 100, 2),
        "false_positive_rate": round(
            len(false_positives) / max(len(deleted), 1) * 100, 2
        ),
        "time_saved_minutes": round(
            len(deleted) * SECONDS_PER_EMAIL / 60, 1
        )
    }
