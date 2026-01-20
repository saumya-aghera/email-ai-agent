import json
from pathlib import Path
from app.models.email import email

def load_emails_from_json(path: str) -> list[email]:
    """Load emails from a JSON file and return a list of Email objects."""
    file_path = Path(path)
    with open(file_path, "r") as f:
        raw_emails = json.load(f)
    
    emails = [email(**item) for item in raw_emails]
    return emails