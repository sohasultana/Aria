from fastapi import FastAPI
from routes import chat_routes, sims_routes, plan_routes, execute_routes

app = FastAPI(title="Workstream A - JSON-backed Backend (LLM stub)")

app.include_router(chat_routes.router, prefix="/chat", tags=["chat"])
app.include_router(sims_routes.router, prefix="/sims", tags=["sims"])
app.include_router(plan_routes.router, prefix="/plan", tags=["plan"])
app.include_router(execute_routes.router, prefix="/execute", tags=["execute"])


@app.get("/health", tags=["health"])
def health():
    return {"ok": True}
