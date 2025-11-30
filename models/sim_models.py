from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class Fact(BaseModel):
    Fact: str
    Type: Optional[str] = "Fact"
    Meta: Optional[Dict[str, Any]] = None

class RoleSimSchema(BaseModel):
    Description: Optional[str] = None
    Facts: List[Fact] = []

class SimStoreSchema(BaseModel):
    __root__: Dict[str, RoleSimSchema]
