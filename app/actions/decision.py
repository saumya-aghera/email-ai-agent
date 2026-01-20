from app.llm.schema import EmailClassification
from app.actions.types import AgentAction
from app.memory.store import load_memory
from app.memory.learning import adjust_importance_threshold
from app.memory.trusted import get_trusted_senders
from app.models.email import email

def decide_action(classification: EmailClassification) -> AgentAction:
    memory = load_memory()
    threshold = adjust_importance_threshold(memory)
    trusted_senders = get_trusted_senders(memory)
    if classification.sender in trusted_senders:
        return AgentAction.ARCHIVE, "Trusted sender"

    if ((classification.category == "Promotion" or classification.category == "Spam") and classification.importance < threshold):
        return AgentAction.DELETE, "Promotion/Spam + low importance"

    return AgentAction.IGNORE, "Default action"