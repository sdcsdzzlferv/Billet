"""TikTok via l'API officielle Content Posting (publication directe)."""
from __future__ import annotations

import json
import secrets
import time
import urllib.parse
from pathlib import Path

import requests

from ..config import DATA, env

API = "https://open.tiktokapis.com/v2"
TOKEN = DATA / "tiktok_token.json"


def authorize() -> None:
    """Connexion unique : ouvre le lien, accepte, puis colle l'adresse de la page sur laquelle tu arrives."""
    state = secrets.token_urlsafe(16)
    params = {
        "client_key": env("TIKTOK_CLIENT_KEY"),
        "scope": "user.info.basic,video.publish",
        "response_type": "code",
        "redirect_uri": env("TIKTOK_REDIRECT_URI"),
        "state": state,
    }
    print("1) Ouvre ce lien et accepte :\n" + "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode(params))
    redirected = input("2) Colle ici l'adresse complète de la page où tu as été redirigé : ").strip()
    query = urllib.parse.parse_qs(urllib.parse.urlparse(redirected).query)
    if query.get("state", [""])[0] != state:
        raise SystemExit("Adresse invalide (state différent). Recommence.")
    _save(_token_request({"grant_type": "authorization_code", "code": query["code"][0],
                          "redirect_uri": env("TIKTOK_REDIRECT_URI")}))
    print("TikTok connecté.")


def _token_request(data: dict) -> dict:
    data |= {"client_key": env("TIKTOK_CLIENT_KEY"), "client_secret": env("TIKTOK_CLIENT_SECRET")}
    r = requests.post(f"{API}/oauth/token/", data=data, timeout=30,
                      headers={"Content-Type": "application/x-www-form-urlencoded"})
    r.raise_for_status()
    tok = r.json()
    if "access_token" not in tok:
        raise RuntimeError(f"TikTok : {tok}")
    tok["expires_at"] = time.time() + tok.get("expires_in", 0) - 300
    return tok


def _save(tok: dict) -> None:
    TOKEN.write_text(json.dumps(tok), encoding="utf-8")


def _access_token() -> str:
    if not TOKEN.exists():
        raise RuntimeError("TikTok non connecté : lance `python -m clipper auth tiktok`")
    tok = json.loads(TOKEN.read_text(encoding="utf-8"))
    if time.time() > tok["expires_at"]:
        tok = _token_request({"grant_type": "refresh_token", "refresh_token": tok["refresh_token"]})
        _save(tok)
    return tok["access_token"]


def _post(path: str, token: str, body: dict | None = None) -> dict:
    r = requests.post(f"{API}{path}", json=body or {}, timeout=60,
                      headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"})
    data = r.json()
    if r.status_code >= 400 or data.get("error", {}).get("code", "ok") != "ok":
        raise RuntimeError(f"TikTok {path} : {data.get('error') or r.text[:300]}")
    return data["data"]


def publish(path: Path, clip: dict, cfg: dict) -> str:
    token = _access_token()
    creator = _post("/post/publish/creator_info/query/", token)
    privacy = cfg["tiktok"]["privacy_level"]
    if privacy not in creator.get("privacy_level_options", [privacy]):
        privacy = creator["privacy_level_options"][0]

    size = path.stat().st_size
    chunk = size if size <= 64 * 1024 * 1024 else 10 * 1024 * 1024
    count = max(1, size // chunk)
    init = _post("/post/publish/video/init/", token, {
        "post_info": {"title": clip["caption"][:2200], "privacy_level": privacy,
                      "disable_comment": False, "disable_duet": False, "disable_stitch": False},
        "source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": chunk,
                        "total_chunk_count": count},
    })
    with open(path, "rb") as f:
        for i in range(count):
            first = i * chunk
            last = size - 1 if i == count - 1 else first + chunk - 1  # le dernier morceau prend le reste
            f.seek(first)
            data = f.read(last - first + 1)
            r = requests.put(init["upload_url"], data=data, timeout=300, headers={
                "Content-Type": "video/mp4", "Content-Range": f"bytes {first}-{last}/{size}"})
            r.raise_for_status()

    for _ in range(60):  # attend la fin du traitement (max ~5 min)
        status = _post("/post/publish/status/fetch/", token, {"publish_id": init["publish_id"]})
        if status.get("status") == "PUBLISH_COMPLETE":
            ids = status.get("publicaly_available_post_id") or status.get("publicly_available_post_id") or []
            user = creator.get("creator_username", "")
            return f"https://www.tiktok.com/@{user}/video/{ids[0]}" if ids else f"publié ({privacy})"
        if status.get("status") == "FAILED":
            raise RuntimeError(f"TikTok a refusé la vidéo : {status.get('fail_reason')}")
        time.sleep(5)
    return f"envoyé, traitement en cours (id {init['publish_id']})"
