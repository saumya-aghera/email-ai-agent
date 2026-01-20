from enum import Enum
class AgentAction(str, Enum):
    DELETE = "delete"
    ARCHIVE = "archive"
    IGNORE = "ignore"