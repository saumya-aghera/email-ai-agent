from datetime import datetime
from dotenv import load_dotenv

from app.actions.decision import decide_action
from app.actions.executer import execute_action
from app.audit.logger import log_agent_decision
from app.explain.builder import build_explanation
from app.memory.feedback import add_feedback
from app.memory.schema import AgentMemory
from app.memory.store import add_memory
from app.metrics.calculator import compute_metrics
load_dotenv()
from fastapi import FastAPI, HTTPException
from data.load_json import load_emails_from_json
from app.llm.client import classify_email_with_llm
from app.rules.rules import apply_rules
from app.utils.logger import log_classification
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
EMAILS = load_emails_from_json("data/inbox.json")

@app.get("/metrics")
def metrics():
    return compute_metrics()
    
@app.post("/feedback/{email_id}")
def feedback(email_id: str, feedback: str):
    add_feedback(email_id, feedback)
    return {"status": "saved"}
    
@app.get("/agent/run/{email_id}")
def classify_email(email_id: str):
    email = next((e for e in EMAILS if str(e.id) == email_id), None)
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")

    classification = classify_email_with_llm(email)

    #apply safety rules
    safe_classification = apply_rules(classification)
    log_classification(email.id, safe_classification)

    #decide action
    action, rule_applied = decide_action(safe_classification)

    #execute action/make decision
    result = execute_action(email_id, action)
    log_agent_decision(email.id, safe_classification, action)

    #store in memory
    add_memory(
        AgentMemory(
            email_id=email_id,
            sender=email.sender,
            category=safe_classification.category,
            importance=safe_classification.importance,
            action=action,
            timestamp=datetime.utcnow()
        )
    )
    explanation = build_explanation(
        classification=safe_classification,
        rule=rule_applied,
        action=action
    )
    return {
    "email_id": email_id,
    "action": action,
    "explanation": explanation
}
