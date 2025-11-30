from services.llm_bridge import call_llm_for_plan
from services.sim_manager import summarize_roles
from models.plan_models import TaskDescription
from models.agent_models import AgentRequest
from typing import List


def generate_plan(user_id: str, roles: List[str], prompt_hint: str = "") -> TaskDescription:
    summaries = summarize_roles(roles)
    prompt = f"User {user_id} asked: {prompt_hint}\nRole summaries:\n"
    for r, s in summaries.items():
        prompt += f"- {r}: {s}\n"

    llm_out = call_llm_for_plan(prompt_hint, summaries)
    agents = [AgentRequest(**a) for a in llm_out.get("agents", [])]
    task = TaskDescription(
        task_id=llm_out["task_id"],
        title=llm_out.get("title"),
        description=llm_out.get("description"),
        created_at=llm_out.get("created_at"),
        agents=agents
    )
    return task
