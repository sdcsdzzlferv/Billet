"""Mémoire du système : vidéos déjà traitées et clips (en attente, publiés, refusés)."""
import json
import threading

from .config import DATA

_PATH = DATA / "state.json"
_LOCK = threading.Lock()


def load() -> dict:
    if _PATH.exists():
        return json.loads(_PATH.read_text(encoding="utf-8"))
    return {"processed_videos": [], "clips": {}}


def save(state: dict) -> None:
    with _LOCK:
        tmp = _PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(_PATH)


def update_clip(clip_id: str, **fields) -> dict:
    state = load()
    state["clips"][clip_id].update(fields)
    save(state)
    return state["clips"][clip_id]
