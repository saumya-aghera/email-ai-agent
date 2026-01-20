from app.actions.types import AgentAction

def execute_action(email_id: int, action: AgentAction):
    """
    Executes the decided action.
    In real systems this would call Gmail/Outlook APIs.
    """
    if action == AgentAction.DELETE:
        return {"email_id": email_id, "status": "deleted"}
    elif action == AgentAction.ARCHIVE:
        return {"email_id": email_id, "status": "archived"}
    else:
        return {"email_id": email_id, "status": "ignored"}