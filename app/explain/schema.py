from pydantic import BaseModel
class Explanation(BaseModel):
    llm_reason: str
    rule_applied: str
    final_decision: str