from typing import Any
from models.agent_models import AgentRequest, AgentResponse
from models.plan_models import TaskDescription
import requests
import datetime

def call_mcp(agent_req: AgentRequest, timeout: int = 8) -> AgentResponse:
    if not agent_req.target_url:
        # simulate an agent result
        return AgentResponse(agent_id=agent_req.agent_id, status="simulated",
                             result={"message": f"Simulated execution for {agent_req.agent_id}", "params": agent_req.params}, raw=None)
    payload = {
        "agent_id": agent_req.agent_id,
        "role": agent_req.role,
        "instruction": agent_req.instruction,
        "params": agent_req.params or {}
    }
    try:
        resp = requests.post(str(agent_req.target_url), json=payload, timeout=timeout)
        try:
            parsed = resp.json()
        except Exception:
            parsed = {"text": resp.text}
        status = "ok" if resp.status_code < 400 else "error"
        return AgentResponse(agent_id=agent_req.agent_id, status=status, result=parsed, raw={"status_code": resp.status_code})
    except Exception as e:
        return AgentResponse(agent_id=agent_req.agent_id, status="error", result={"error": str(e)}, raw=None)


def execute_task(task: TaskDescription):
    per_agent = []
    aggregated = {"task_id": task.task_id, "agents": {}}
    for agent in task.agents:
        r = call_mcp(agent)
        per_agent.append(r)
        aggregated["agents"][agent.agent_id] = {"status": r.status, "result_summary": r.result}
    aggregated["executed_at"] = datetime.datetime.utcnow().isoformat() + "Z"
    return {"task_id": task.task_id, "aggregated": aggregated, "per_agent": [p.dict() for p in per_agent]}
