import os
import json
from openai import OpenAI
from app.llm.schema import EmailClassification
from app.llm.prompt import SYSTEM_PROMPT, build_prompt

def get_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")
    return OpenAI(api_key=api_key)

def classify_email_with_llm(email, retries=0):
    # Mock response
    try:
        from app.llm.schema import EmailClassification
        return EmailClassification(
            category="Critical",
            importance=91,
            reason="Mocked: Important",
            sender=email.sender
        )
    except Exception:
        return EmailClassification(
            category="Unknown",
            importance=50,
            reason="LLM unavailable, using fallback",
            sender=email.sender
        )
# def classify_email_with_llm(email, retries=2):
#     client = get_client()

#     for attempt in range(retries + 1):
#         try:
#             response = client.chat.completions.create(
#                 model="gpt-4o-mini",
#                 messages=[
#                     {"role": "system", "content": SYSTEM_PROMPT},
#                     {"role": "user", "content": build_prompt(email)}
#                 ],
#                 temperature=0
#             )

#             raw_output = response.choices[0].message.content
#             parsed = json.loads(raw_output)
#             return EmailClassification(**parsed)

#         except Exception:
#             if attempt == retries:
#                 raise
