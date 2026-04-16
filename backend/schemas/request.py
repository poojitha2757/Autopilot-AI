from pydantic import BaseModel

class AgentRequest(BaseModel):
    command: str