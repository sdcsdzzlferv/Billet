"""Agent 1 — Chercheur : récupère les campagnes Content Rewards et les classe.

Aucun appel IA ici : un calcul simple suffit et ne coûte rien.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone

import requests
import yaml

from .config import ROOT, env

# Les noms de champs varient selon la source (scraper Apify, saisie manuelle) :
# on essaie plusieurs noms pour chaque information.
FIELDS = {
    "name": ["title", "name", "campaignName", "campaign_name"],
    "url": ["campaignUrl", "url", "campaign_url", "link"],
    "cpm": ["rewardPer1kUsd", "cpm", "rewardPer1k", "reward_per_1k", "rewardPer1000Views", "ratePer1k", "rate"],
    "budget_total": ["totalBudgetUsd", "budget_total", "totalBudget", "total_budget", "budget"],
    "budget_left": ["budgetRemainingUsd", "budget_left", "budgetLeft", "remainingBudget", "remaining_budget"],
    "paid_out": ["budgetSpentUsd", "paid_out", "paidOut", "budgetUsed", "spent", "amountPaid"],
    "burn_per_day": ["burn_per_day", "burnRate", "burn_rate", "dailyBurn"],
    "platforms": ["platforms", "allowedPlatforms", "platform"],
    "category": ["category", "categories", "type", "niche"],
    "sources": ["resourceUrls", "sources", "contentLinks", "content_links", "assets", "sourceLinks"],
    "requirements": ["requirements", "rules", "instructions"],
    "description": ["description"],
    "payout_rules": ["payoutDetails"],
    "funded_at": ["fundedAt", "funded_at"],
    "type": ["campaignType"],
}


def _pick(raw: dict, key: str):
    for name in FIELDS[key]:
        if raw.get(name) not in (None, "", []):
            return raw[name]
    return None


def _num(value) -> float | None:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    match = re.search(r"[\d.,]+", str(value).replace("\u202f", "").replace(" ", ""))
    if not match:
        return None
    text = match.group().replace(",", "")
    try:
        return float(text)
    except ValueError:
        return None


def _list(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [v.strip() for v in re.split(r"[,;|]", value) if v.strip()]
    return [str(v.get("url", v) if isinstance(v, dict) else v) for v in value]


def normalize(raw: dict) -> dict:
    total = _num(_pick(raw, "budget_total"))
    left = _num(_pick(raw, "budget_left"))
    paid = _num(_pick(raw, "paid_out"))
    if left is None and total is not None and paid is not None:
        left = total - paid
    sources = _list(_pick(raw, "sources"))
    burn = _num(_pick(raw, "burn_per_day"))
    funded = _pick(raw, "funded_at")
    if burn is None and funded and total and left is not None:
        try:
            age = (datetime.now(timezone.utc) - datetime.fromisoformat(str(funded).replace("Z", "+00:00"))).days
            burn = (total - left) / max(age, 1)  # dépense moyenne par jour depuis le lancement
        except ValueError:
            pass
    rules = " ".join(str(x) for x in (_pick(raw, "requirements"), _pick(raw, "payout_rules"),
                                       _pick(raw, "description")) if x)
    return {
        "name": str(_pick(raw, "name") or "Sans nom"),
        "url": str(_pick(raw, "url") or ""),
        "cpm": _num(_pick(raw, "cpm")) or 0.0,
        "budget_total": total,
        "budget_left": left,
        "burn_per_day": burn,
        "type": str(_pick(raw, "type") or "").lower(),
        "platforms": [p.lower() for p in _list(_pick(raw, "platforms"))],
        "category": " ".join(_list(_pick(raw, "category"))).lower(),
        "sources": [s for s in sources if s.startswith("http")],
        "requirements": rules[:1500],
    }


def fetch(cfg: dict) -> list[dict]:
    c = cfg["campaigns"]
    if c["source"] == "file":
        with open(ROOT / "campaigns.yaml", encoding="utf-8") as f:
            items = yaml.safe_load(f) or []
    else:
        resp = requests.post(
            f"https://api.apify.com/v2/acts/{c['apify_actor']}/run-sync-get-dataset-items",
            params={"token": env("APIFY_TOKEN")},
            json=c.get("apify_input") or {},
            timeout=600,
        )
        resp.raise_for_status()
        items = resp.json()
    return [normalize(x) for x in items if isinstance(x, dict)]


def _add_manual_sources(campaigns: list[dict]) -> None:
    path = ROOT / "sources.yaml"
    if not path.exists():
        return
    mapping = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    for camp in campaigns:
        for key, urls in mapping.items():
            if key.lower() in camp["name"].lower():
                camp["sources"] = list(dict.fromkeys(camp["sources"] + list(urls)))


def score(camp: dict, cfg: dict) -> tuple[float, str]:
    """Renvoie (score, raison). Score 0 = campagne écartée."""
    c = cfg["campaigns"]
    if camp["type"] == "ugc":
        return 0, "campagne UGC (il faut se filmer), pas du clipping"
    allowed = " ".join(camp["platforms"])
    if allowed and not any(p in allowed for p in cfg["platforms"]):
        return 0, "plateformes non compatibles"
    if camp["cpm"] < c["min_cpm"]:
        return 0, f"CPM trop bas ({camp['cpm']})"
    left, total = camp["budget_left"], camp["budget_total"]
    if left is not None and left < c["min_budget_left"]:
        return 0, f"budget presque épuisé ({left:.0f} restants)"
    ratio = (left / total) if (left is not None and total) else 0.5
    if ratio < c["min_budget_left_ratio"]:
        return 0, f"seulement {ratio:.0%} du budget restant"
    days_left = (left / camp["burn_per_day"]) if (left and camp["burn_per_day"]) else None
    if days_left is not None and days_left < c["min_days_left"]:
        return 0, f"budget vide dans ~{days_left:.1f} jours"
    if not camp["sources"]:
        return 0, "aucun lien de contenu (ajoute-le dans sources.yaml)"

    weights = c["category_weights"]
    weight = next((w for k, w in weights.items() if k != "default" and k in camp["category"]),
                  weights.get("default", 1.0))
    # Plus de budget restant = plus de vues payées possibles (plafonné à 5 000).
    room = min(left if left is not None else 2000, 5000) / 5000
    # Moins de concurrence quand une grosse part du budget reste.
    value = camp["cpm"] * weight * (0.4 + 0.6 * room) * (0.5 + 0.5 * ratio)
    why = f"CPM {camp['cpm']}, {ratio:.0%} restant, thème x{weight}"
    if days_left is not None:
        why += f", ~{days_left:.0f} j de budget"
    return round(value, 3), why


def rank(cfg: dict) -> list[dict]:
    campaigns = fetch(cfg)
    _add_manual_sources(campaigns)
    for camp in campaigns:
        camp["score"], camp["why"] = score(camp, cfg)
    return sorted(campaigns, key=lambda x: x["score"], reverse=True)
