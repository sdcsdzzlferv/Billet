"""Publication sur chaque plateforme. publish_all renvoie {plateforme: lien ou erreur}."""
from __future__ import annotations

from pathlib import Path


def publish_all(clip: dict, cfg: dict) -> dict:
    from . import instagram, tiktok, youtube
    funcs = {"youtube": youtube.publish, "tiktok": tiktok.publish, "instagram": instagram.publish}
    results = {}
    for platform in clip["platforms"]:
        try:
            results[platform] = {"ok": True, "url": funcs[platform](Path(clip["file"]), clip, cfg)}
        except Exception as exc:  # une plateforme en panne ne bloque pas les autres
            results[platform] = {"ok": False, "error": str(exc)[:300]}
    return results
