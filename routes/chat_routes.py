from fastapi import APIRouter
from models.chat_models import ChatRequestSchema
from services.sim_manager import summarize_roles, get_role, upsert_role
from services.llm_bridge import call_llm_for_chat

router = APIRouter()


@router.post("")
def chat_endpoint(req: ChatRequestSchema):
    # 1) prepare summaries
    summaries = summarize_roles(req.roles if req.roles else None)

    # 2) call LLM stub
    prompt = f"User message: {req.message}\nMetadata: {req.metadata}"
    llm_out = call_llm_for_chat(prompt, summaries)

    applied = []
    for act in llm_out.get("actions", []):
        if act.get("op") == "upsert_role":
            role = act.get("role")
            data = act.get("data", {})
            merged = upsert_role(role, data)
            applied.append({"role": role, "merged_count": len(merged.get("Facts", []))})

    return {"ok": True, "llm_response": llm_out, "applied": applied}
