from pydantic import BaseModel
from typing import List, Any

class LogEntry(BaseModel):
    step: str
    message: str
    status: str
    timestamp: str

class AgentResponse(BaseModel):
    tasks: List[str]
    plan: List[str]
    result: Any
    logs: List[LogEntry]