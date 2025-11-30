from pydantic import BaseModel, HttpUrl
from typing import Optional, Dict, Any

class AgentRequest(BaseModel):
    agent_id: str
    role: str
    instruction: str
    target_url: Optional[HttpUrl] = None
    params: Optional[Dict[str, Any]] = {}

class AgentResponse(BaseModel):
    agent_id: str
    status: str
    result: Optional[Dict[str, Any]] = None
    raw: Optional[Any] = None
