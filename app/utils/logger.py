import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("rules_engine")

def log_classification(email_id, classification):
    logger.info(f"Email {email_id} classified as {classification.json()}")