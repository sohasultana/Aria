from typing import Optional, Dict, Any, List
from utils.file_store import read_sims, write_sims
import json


def list_roles() -> List[str]:
    store = read_sims()
    return list(store.keys())


def get_role(role: str) -> Optional[Dict[str, Any]]:
    store = read_sims()
    return store.get(role)


def upsert_role(role: str, role_data: Dict[str, Any]) -> Dict[str, Any]:
    store = read_sims()
    existing = store.get(role, {})
    merged = existing.copy()

    # Description overwrite if provided
    if "Description" in role_data:
        merged["Description"] = role_data["Description"]

    # Merge Facts by naive dedupe
    existing_facts = existing.get("Facts", []) if existing else []
    new_facts = role_data.get("Facts", []) or []
    known = set(json.dumps(f, sort_keys=True) for f in existing_facts)
    combined = existing_facts.copy()
    for f in new_facts:
        key = json.dumps(f, sort_keys=True)
        if key not in known:
            combined.append(f)
            known.add(key)
    merged["Facts"] = combined
    store[role] = merged
    write_sims(store)
    return merged


def delete_role(role: str) -> bool:
    store = read_sims()
    if role in store:
        del store[role]
        write_sims(store)
        return True
    return False


def summarize_roles(roles: Optional[List[str]] = None) -> Dict[str, str]:
    store = read_sims()
    out = {}
    chosen = roles if roles else list(store.keys())
    for r in chosen:
        s = store.get(r)
        if not s:
            continue
        facts = s.get("Facts", [])
        top3 = []
        for f in facts[:3]:
            if isinstance(f, dict):
                top3.append(f.get("Fact", str(f)))
            else:
                top3.append(str(f))
        out[r] = f"{s.get('Description','')}. Facts: " + "; ".join(top3)
    return out
