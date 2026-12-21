"""Trouve et télécharge les vidéos sources d'une campagne (yt-dlp : YouTube, Twitch, Drive, Kick...)."""
from __future__ import annotations

from pathlib import Path

import yt_dlp

from .config import DATA

VIDEOS = DATA / "videos"
VIDEOS.mkdir(exist_ok=True)


def _entries(url: str, limit: int) -> list[dict]:
    opts = {"quiet": True, "extract_flat": "in_playlist", "playlistend": limit * 4, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    if not info:
        return []
    if info.get("entries") is None:
        return [info]
    out = []
    for e in info["entries"]:
        if e and e.get("entries"):          # chaîne avec onglets (vidéos, lives...)
            out.extend(x for x in e["entries"] if x)
        elif e:
            out.append(e)
    return out


def pick_videos(urls: list[str], processed: set[str], limit: int, max_minutes: int) -> list[dict]:
    """Les vidéos les plus récentes, pas encore traitées, de durée raisonnable."""
    chosen = []
    for url in urls:
        try:
            entries = _entries(url, limit)
        except Exception as exc:  # lien mort, privé, etc.
            print(f"  ! Impossible de lire {url} : {exc}")
            continue
        for e in entries:
            vid = e.get("id") or e.get("url")
            link = e.get("webpage_url") or e.get("url") or url
            dur = e.get("duration")
            if not vid or vid in processed:
                continue
            if dur and (dur < 60 or dur > max_minutes * 60):
                continue
            chosen.append({"id": str(vid), "url": link, "title": e.get("title") or ""})
            if len(chosen) >= limit:
                return chosen
    return chosen


def download(video: dict) -> Path:
    target = VIDEOS / f"{video['id']}.mp4"
    if target.exists():
        return target
    opts = {
        "quiet": True,
        "format": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]/b",
        "merge_output_format": "mp4",
        "outtmpl": str(VIDEOS / f"{video['id']}.%(ext)s"),
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([video["url"]])
    if not target.exists():  # extension différente : on prend ce qui a été téléchargé
        found = sorted(VIDEOS.glob(f"{video['id']}.*"))
        if not found:
            raise RuntimeError(f"Téléchargement échoué : {video['url']}")
        return found[0]
    return target
