import json
from pathlib import Path
from threading import Lock
from typing import Dict, Any

_LOCK = Lock()
BASE = Path("data")
BASE.mkdir(parents=True, exist_ok=True)
SIMS_PATH = BASE / "sims.json"


def read_sims() -> Dict[str, Any]:
    if not SIMS_PATH.exists():
        return {}
    with SIMS_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_sims(data: Dict[str, Any]) -> None:
    with _LOCK:
        SIMS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with SIMS_PATH.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
