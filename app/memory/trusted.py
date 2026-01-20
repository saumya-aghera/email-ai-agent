def get_trusted_senders(memory):
    return {
        m["sender"] for m in memory
        if m.get("feedback") == "wrong"
    }