def adjust_importance_threshold(memory):
    wrong_deletions = [
        m for m in memory
        if m.get("feedback") == "wrong" and m["action"] == "delete"
    ]

    if len(wrong_deletions) >= 3:
        return 10  # become more conservative

    return 20