from fastapi import APIRouter, HTTPException
from services.mcp_client import execute_task
from models.plan_models import TaskDescription

router = APIRouter()


@router.post("")
def execute_endpoint(payload: dict):
    if "task" not in payload:
        raise HTTPException(status_code=400, detail="missing task in request")
    task = TaskDescription(**payload["task"])
    result = execute_task(task)
    return result
