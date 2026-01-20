from pydantic import BaseModel, Field
from typing import Literal

EmailCategory = Literal[
    "Spam",
    "Promotion",
    "Newsletter",
    "Notification",
    "Personal",
    "Work",
    "Critical"
]

class EmailClassification(BaseModel):
    category: EmailCategory
    importance: int = Field(ge=0, le=100)
    reason: str
    can_delete: bool = True
    sender: str