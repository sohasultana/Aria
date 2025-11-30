from pydantic import BaseModel
from typing import List, Optional
from models.agent_models import AgentRequest

class TaskDescription(BaseModel):
    task_id: str
    title: Optional[str] = None
    description: Optional[str] = None
    created_at: str
    agents: List[AgentRequest]
