from pydantic import BaseModel
from datetime import datetime
class email(BaseModel):
    id: int
    sender: str
    subject: str
    body: str
    timestamp: datetime
