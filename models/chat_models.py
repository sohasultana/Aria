from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class ChatRequestSchema(BaseModel):
    user_id: str
    message: str
    roles: Optional[List[str]] = []
    metadata: Optional[Dict[str, Any]] = {}
