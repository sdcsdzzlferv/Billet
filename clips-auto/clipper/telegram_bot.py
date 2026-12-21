"""Agent 3 — Validateur : t'envoie chaque clip sur Telegram avec les boutons Valider / Refuser.

Seuls les messages venant de TON compte (TELEGRAM_CHAT_ID) sont pris en compte.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import requests

from . import state
from .config import env
from .publishers import publish_all

NAMES = {"youtube": "YouTube Shorts", "tiktok": "TikTok", "instagram": "Instagram Reels"}


def _api(method: str, files=None, **params) -> dict:
    url = f"https://api.telegram.org/bot{env('TELEGRAM_BOT_TOKEN')}/{method}"
    r = requests.post(url, data=params, files=files, timeout=120)
    data = r.json()
    if not data.get("ok"):
        raise RuntimeError(f"Telegram {method} : {data.get('description')}")
    return data["result"]


def send_for_review(clip_id: str, clip: dict) -> None:
    caption = (
        f"🎬 {clip['title']}\n"
        f"Campagne : {clip['campaign']} (CPM {clip['cpm']})\n"
        f"Potentiel : {clip['virality']}/10 · {clip['end'] - clip['start']:.0f} s\n"
        f"Plateformes : {', '.join(NAMES[p] for p in clip['platforms'])}\n\n"
        f"{clip['caption']}"
    )[:1024]
    keyboard = {"inline_keyboard": [[
        {"text": "✅ Valider et publier", "callback_data": f"ok:{clip_id}"},
        {"text": "❌ Refuser", "callback_data": f"no:{clip_id}"},
    ]]}
    with open(clip["file"], "rb") as f:
        _api("sendVideo", files={"video": f}, chat_id=env("TELEGRAM_CHAT_ID"), caption=caption,
             supports_streaming="true", reply_markup=json.dumps(keyboard))


def _say(text: str) -> None:
    _api("sendMessage", chat_id=env("TELEGRAM_CHAT_ID"), text=text, disable_web_page_preview="true")


def _handle(callback: dict, cfg: dict) -> None:
    _api("answerCallbackQuery", callback_query_id=callback["id"])
    if str(callback["from"]["id"]) != env("TELEGRAM_CHAT_ID"):
        return  # quelqu'un d'autre : ignoré
    action, clip_id = callback["data"].split(":", 1)
    clips = state.load()["clips"]
    clip = clips.get(clip_id)
    msg = callback["message"]
    _api("editMessageReplyMarkup", chat_id=msg["chat"]["id"], message_id=msg["message_id"],
         reply_markup=json.dumps({"inline_keyboard": []}))
    if not clip or clip["status"] != "pending":
        _say("Ce clip a déjà été traité.")
        return
    if action == "no":
        state.update_clip(clip_id, status="rejected")
        Path(clip["file"]).unlink(missing_ok=True)
        _say("❌ Clip refusé et supprimé.")
        return

    state.update_clip(clip_id, status="publishing")
    _say(f"⏳ Publication de « {clip['title']} »…")
    results = publish_all(clip, cfg)
    ok = all(r["ok"] for r in results.values())
    state.update_clip(clip_id, status="published" if ok else "partial", results=results)
    lines = [("✅ " if r["ok"] else "⚠️ ") + f"{NAMES[p]} : " + (r["url"] if r["ok"] else r["error"])
             for p, r in results.items()]
    lines.append(f"\n👉 Soumets ces liens sur Content Rewards : {clip['campaign_url']}")
    _say("\n".join(lines))


def run(cfg: dict) -> None:
    print("Bot Telegram en écoute (Ctrl+C pour arrêter)…")
    offset = None
    while True:
        try:
            updates = _api("getUpdates", timeout=50, offset=offset or "",
                           allowed_updates=json.dumps(["callback_query", "message"]))
        except Exception as exc:
            print(f"Connexion Telegram perdue ({exc}), nouvel essai dans 10 s")
            time.sleep(10)
            continue
        for u in updates:
            offset = u["update_id"] + 1
            if "callback_query" in u:
                try:
                    _handle(u["callback_query"], cfg)
                except Exception as exc:
                    _say(f"⚠️ Erreur : {exc}")
            elif u.get("message", {}).get("text") == "/start":
                print(f"Ton TELEGRAM_CHAT_ID est : {u['message']['chat']['id']}")


def print_chat_id() -> None:
    """Aide à la configuration : envoie /start à ton bot, puis lance cette commande."""
    for u in _api("getUpdates"):
        if "message" in u:
            chat = u["message"]["chat"]
            print(f"TELEGRAM_CHAT_ID={chat['id']}  ({chat.get('first_name', '')})")
