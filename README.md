# Email AI Agent – Intelligent Inbox Cleanup

## Problem
Modern inboxes are overwhelmed with low-value emails. Rule-based filters lack flexibility, while naive AI systems risk deleting important messages.

This project builds a **safe, explainable AI agent** that automatically classifies and deletes emails while learning from user feedback.

---

## Architecture

Inbox → LLM Classifier → Safety Rules → Decision Engine → Action  
                                             ↑  
                                         Memory + Feedback  

---

## Agent Loop
1. Load email
2. Classify via LLM (mocked for development)
3. Apply hard safety rules
4. Decide action using learned thresholds
5. Execute (delete / archive)
6. Store decision in memory
7. Learn from user feedback

---

## Safety Mechanisms (How do you prevent LLM mistakes?)

- **Protected categories** (Personal, Work, Critical) are never deleted
- **Hard importance thresholds** override LLM scores
- **Fallback behavior** if LLM fails or times out
- **Human-in-the-loop feedback** via undo actions
- **Explainability** for every decision

The agent never blindly trusts the LLM.

---

## Learning & Adaptation (How does your agent improve?)

The agent improves by:
- Tracking incorrect deletions
- Increasing deletion thresholds after mistakes
- Automatically trusting senders flagged by users
- Becoming more conservative over time

Learning is driven by **explicit user feedback**, not opaque retraining.

---

## Metrics & Impact
- % of emails deleted
- False positive rate
- Estimated time saved

Exposed via `/metrics` endpoint.

---

## Explainability
Every action includes:
- LLM reasoning
- Rule applied
- Final decision

Example:
> Deleted because: Promotion email, importance 8, sender not trusted

---

## Tradeoffs
- Uses heuristic learning instead of online model retraining
- Mocked LLM for cost and reliability during development
- JSON memory store instead of vector DB for simplicity

---

## What Would I Change in Production?
- Replace JSON memory with a database
- Add vector embeddings for semantic memory
- Use async queues for email processing
- Add user-specific models and permissions
- Integrate Gmail API with label-based actions

---

## Tech Stack
- FastAPI
- Python
- OpenAI (mocked)
- React (optional dashboard)
