from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from services.plan_service import generate_plan

router = APIRouter()


class PlanRequest(BaseModel):
    user_id: str
    roles: List[str]
    prompt_hint: Optional[str] = ""


@router.post("")
def plan_endpoint(req: PlanRequest):
    try:
        task = generate_plan(req.user_id, req.roles, req.prompt_hint)
        return task.dict()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
