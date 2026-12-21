"""Instagram Reels via l'API officielle Instagram (connexion Instagram, compte pro ou créateur).

La vidéo est envoyée directement depuis ton PC (upload "resumable") : pas besoin de l'héberger en ligne.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import requests

from ..config import DATA, env

TOKEN = DATA / "instagram_token.json"


def _token(cfg: dict) -> str:
    """Le jeton dure 60 jours : on le renouvelle automatiquement tous les ~50 jours."""
    saved = json.loads(TOKEN.read_text(encoding="utf-8")) if TOKEN.exists() else {
        "access_token": env("INSTAGRAM_ACCESS_TOKEN"), "refreshed_at": 0}
    if time.time() - saved["refreshed_at"] > 50 * 86400:
        r = requests.get("https://graph.instagram.com/refresh_access_token", timeout=30,
                         params={"grant_type": "ig_refresh_token", "access_token": saved["access_token"]})
        if r.ok:
            saved = {"access_token": r.json()["access_token"], "refreshed_at": time.time()}
            TOKEN.write_text(json.dumps(saved), encoding="utf-8")
    return saved["access_token"]


def _check(r: requests.Response) -> dict:
    data = r.json()
    if r.status_code >= 400 or "error" in data:
        raise RuntimeError(f"Instagram : {data.get('error', {}).get('message', r.text[:300])}")
    return data


def publish(path: Path, clip: dict, cfg: dict) -> str:
    token = _token(cfg)
    base = f"https://graph.instagram.com/{cfg['instagram']['graph_version']}"
    user = env("INSTAGRAM_USER_ID")

    container = _check(requests.post(f"{base}/{user}/media", timeout=60, data={
        "media_type": "REELS", "upload_type": "resumable", "caption": clip["caption"][:2200],
        "share_to_feed": "true", "access_token": token}))["id"]

    size = path.stat().st_size
    with open(path, "rb") as f:
        r = requests.post(
            f"https://rupload.facebook.com/ig-api-upload/{cfg['instagram']['graph_version']}/{container}",
            data=f, timeout=600,
            headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(size)})
    _check(r)

    for _ in range(60):  # attend la fin du traitement (max ~5 min)
        status = _check(requests.get(f"{base}/{container}", timeout=30,
                                     params={"fields": "status_code,status", "access_token": token}))
        if status.get("status_code") == "FINISHED":
            break
        if status.get("status_code") == "ERROR":
            raise RuntimeError(f"Instagram a refusé la vidéo : {status.get('status')}")
        time.sleep(5)
    else:
        raise RuntimeError("Instagram : traitement trop long, réessaie plus tard.")

    media = _check(requests.post(f"{base}/{user}/media_publish", timeout=60,
                                 data={"creation_id": container, "access_token": token}))["id"]
    link = _check(requests.get(f"{base}/{media}", timeout=30,
                               params={"fields": "permalink", "access_token": token}))
    return link.get("permalink", f"publié (id {media})")
