from app.llm.schema import EmailClassification
from typing import List

MIN_THRESHOLD_TO_DELETE = 30

SAFE_CATEGORIES = ["Personal", "Work", "Critical"]

def apply_rules(classification: EmailClassification) -> EmailClassification:
    safe_classification = classification
    safe_classification.can_delete = classification.category not in SAFE_CATEGORIES
    if classification.category in SAFE_CATEGORIES:
        safe_classification.importance = max(classification.importance, MIN_THRESHOLD_TO_DELETE)
        safe_classification.reason += " | protected category."

    if classification.category not in SAFE_CATEGORIES and classification.importance > 90:
        safe_classification.importance = 90
        safe_classification.reason += " | adjusted importance to minimum threshold."

    return safe_classification