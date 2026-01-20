def build_explanation(classification, rule, action):
    return {
        "why": f"Deleted because: {classification.category} email, "
               f"importance {classification.importance}, "
               f"sender not trusted",
        "llm_reason": classification.reason,
        "rule_applied": rule,
        "action": action
    }