"""Commandes :
  python -m clipper campagnes        Classement des campagnes (sans rien produire)
  python -m clipper produire         Cherche, découpe et t'envoie les clips sur Telegram
  python -m clipper bot              Attend tes validations et publie (à laisser tourner)
  python -m clipper auth youtube     Connexion unique à YouTube
  python -m clipper auth tiktok      Connexion unique à TikTok
  python -m clipper telegram-id      Affiche ton TELEGRAM_CHAT_ID
"""
from __future__ import annotations

import argparse
import hashlib
import sys

from . import campaigns, state
from .config import DATA, load_config


def cmd_campagnes(cfg: dict) -> list[dict]:
    ranked = campaigns.rank(cfg)
    print(f"{'Score':>6}  {'CPM':>5}  {'Reste':>8}  Campagne — raison")
    for c in ranked:
        left = f"{c['budget_left']:.0f}" if c["budget_left"] is not None else "?"
        print(f"{c['score']:>6}  {c['cpm']:>5}  {left:>8}  {c['name'][:45]} — {c['why']}")
    return [c for c in ranked if c["score"] > 0]


def cmd_produire(cfg: dict) -> None:
    from . import highlights, render, sources, telegram_bot, transcribe

    p, ai = cfg["production"], cfg["ai"]
    chosen = cmd_campagnes(cfg)[: cfg["campaigns"]["top_n"]]
    if not chosen:
        print("Aucune campagne intéressante pour l'instant.")
        return
    made = 0
    st = state.load()
    for camp in chosen:
        allowed = " ".join(camp["platforms"])
        targets = [x for x in cfg["platforms"] if not allowed or x in allowed]
        print(f"\n▶ {camp['name']} → {', '.join(targets)}")
        videos = sources.pick_videos(camp["sources"], set(st["processed_videos"]),
                                     p["videos_per_campaign"], p["max_source_minutes"])
        for vid in videos:
            if made >= p["clips_per_run"]:
                break
            print(f"  Vidéo : {vid['title'][:70]}")
            try:
                path = sources.download(vid)
                segs = transcribe.transcribe(path, p["whisper_model"], p["language"])
                found = highlights.find_highlights(
                    segs, video_title=vid["title"], campaign=camp, n=p["clips_per_video"],
                    min_s=p["min_clip_seconds"], max_s=p["max_clip_seconds"],
                    model=ai["model"], effort=ai["effort"])
            except Exception as exc:
                print(f"  ! Vidéo ignorée : {exc}")
                continue
            for i, h in enumerate(found):
                if made >= p["clips_per_run"]:
                    break
                clip_id = hashlib.sha1(f"{vid['id']}-{h['start']}".encode()).hexdigest()[:10]
                out = DATA / "clips" / f"{clip_id}.mp4"
                try:
                    render.render(path, segs, h, out, p["layout"])
                except Exception as exc:
                    print(f"  ! Rendu échoué : {exc}")
                    continue
                clip = {**h, "file": str(out), "campaign": camp["name"], "campaign_url": camp["url"],
                        "cpm": camp["cpm"], "platforms": targets, "source": vid["url"], "status": "pending"}
                st = state.load()
                st["clips"][clip_id] = clip
                state.save(st)
                telegram_bot.send_for_review(clip_id, clip)
                made += 1
                print(f"  ✓ Clip {i + 1} envoyé sur Telegram ({h['virality']}/10) : {h['title']}")
            st = state.load()
            st["processed_videos"].append(vid["id"])
            state.save(st)
            path.unlink(missing_ok=True)  # la vidéo source n'est plus utile : on libère de la place
        if made >= p["clips_per_run"]:
            break
    print(f"\nTerminé : {made} clip(s) en attente de ta validation sur Telegram.")


def main() -> None:
    parser = argparse.ArgumentParser(prog="clipper", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("commande", choices=["campagnes", "produire", "bot", "auth", "telegram-id"])
    parser.add_argument("plateforme", nargs="?", choices=["youtube", "tiktok"])
    args = parser.parse_args()
    cfg = load_config()

    if args.commande == "campagnes":
        cmd_campagnes(cfg)
    elif args.commande == "produire":
        cmd_produire(cfg)
    elif args.commande == "bot":
        from . import telegram_bot
        telegram_bot.run(cfg)
    elif args.commande == "telegram-id":
        from . import telegram_bot
        telegram_bot.print_chat_id()
    elif args.commande == "auth":
        if args.plateforme == "youtube":
            from .publishers import youtube
            youtube.authorize()
        elif args.plateforme == "tiktok":
            from .publishers import tiktok
            tiktok.authorize()
        else:
            sys.exit("Précise : auth youtube  ou  auth tiktok")


if __name__ == "__main__":
    main()
