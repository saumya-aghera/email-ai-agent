from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AgentMemory(BaseModel):
    email_id: str
    sender: str
    category: str
    importance: int
    action: str
    feedback: Optional[str] = None  # correct | wrong
    timestamp: datetime