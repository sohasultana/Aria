"""
LLM Bridge (local placeholder/stub).

Two public functions:
 - call_llm_for_chat(prompt: str, role_summaries: dict) -> dict
 - call_llm_for_plan(prompt_hint: str, role_summaries: dict) -> dict

Both return structured JSON that the rest of the system expects.
Replace contents to integrate a real LLM.
"""
import uuid
import datetime
from typing import Dict, Any, List


def call_llm_for_chat(prompt: str, role_summaries: Dict[str, str]) -> Dict[str, Any]:
    """
    Returns:
      {
        "response_text": "...",
        "actions": [
          {"op": "upsert_role", "role": "Student", "data": {...}},
          ...
        ]
      }
    """
    resp_text = f"LLM-stub echo: {prompt[:200]}"
    actions: List[Dict[str, Any]] = []

    # simple heuristic: if prompt contains "study" create a memory in Student
    if "study" in prompt.lower():
        actions.append({
            "op": "upsert_role",
            "role": "Student",
            "data": {
                "Facts": [
                    {"Fact": "Said they need to study (LLM added memory)", "Type": "Memory"}
                ]
            }
        })

    # if prompt mentions "call parents" add to Son
    if "call" in prompt.lower() and "parent" in prompt.lower():
        actions.append({
            "op": "upsert_role",
            "role": "Son",
            "data": {
                "Facts": [
                    {"Fact": "Plan to call parents (LLM suggestion)", "Type": "Plan"}
                ]
            }
        })

    return {"response_text": resp_text, "actions": actions}


def call_llm_for_plan(prompt_hint: str, role_summaries: Dict[str, str]) -> Dict[str, Any]:
    """
    Returns TaskDescription-like JSON:
    {
      "task_id": "...",
      "title": "...",
      "description": "...",
      "created_at": "...",
      "agents": [ {agent...}, ... ]
    }
    """
    tid = str(uuid.uuid4())
    now = datetime.datetime.utcnow().isoformat() + "Z"

    # stub agents: simulated flight & hotel search
    agents = [
        {
            "agent_id": "search_flights",
            "role": "air_search",
            "instruction": "Search flights matching constraints",
            "target_url": None,
            "params": {"hint": prompt_hint}
        },
        {
            "agent_id": "search_hotels",
            "role": "hotel_search",
            "instruction": "Search hotels matching constraints",
            "target_url": None,
            "params": {"hint": prompt_hint}
        }
    ]

    return {
        "task_id": tid,
        "title": "Stub Plan",
        "description": f"Plan generated from hint: {prompt_hint}",
        "created_at": now,
        "agents": agents
    }
