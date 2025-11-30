from fastapi import APIRouter, HTTPException
from models.sim_models import RoleSimSchema
from services.sim_manager import list_roles, get_role, upsert_role, delete_role

router = APIRouter()


@router.get("")
def get_roles():
    return {"roles": list_roles()}


@router.get("/{role}")
def get_role_endpoint(role: str):
    r = get_role(role)
    if not r:
        raise HTTPException(status_code=404, detail="role not found")
    return r


@router.post("/{role}")
def upsert_role_endpoint(role: str, role_data: RoleSimSchema):
    saved = upsert_role(role, role_data.dict())
    return {"ok": True, "role": role, "saved": saved}


@router.delete("/{role}")
def delete_role_endpoint(role: str):
    ok = delete_role(role)
    if not ok:
        raise HTTPException(status_code=404, detail="role not found")
    return {"ok": True, "deleted": role}
