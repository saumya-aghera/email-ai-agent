from datetime import datetime
import json

def log_agent_decision(email_id, classification, action):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "email_id": email_id,
        "category": classification.category,
        "importance": classification.importance,
        "action": action,
        "reason": classification.reason
    }

    with open("agent_audit.log", "a") as f:
        f.write(json.dumps(log_entry) + "\n")