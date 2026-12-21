"""Le seul appel IA du système : choisir les meilleurs moments d'une vidéo.

Économie de tokens :
- la transcription est compactée (une ligne horodatée par phrase, sans les mots détaillés) ;
- un seul appel par vidéo, avec réponse JSON imposée (pas d'aller-retour).
"""
from __future__ import annotations

import json

import anthropic

SYSTEM = """Tu es un monteur expert en clips viraux courts (YouTube Shorts, TikTok, Reels).
On te donne la transcription horodatée d'une vidéo. Choisis les passages qui feront le plus de vues.

Ce qui fait des vues (par ordre d'importance) :
1. La rétention des 2 premières secondes : le clip doit COMMENCER sur la phrase la plus forte
   (affirmation choc, question qui intrigue, chiffre surprenant, désaccord, émotion forte, « personne ne parle de ça »).
   Jamais de mise en place, de salutations ou de « alors euh » au début : coupe directement dans l'action.
2. Le taux de visionnage complet : un seul sujet, compréhensible sans contexte, rythme dense, aucun temps mort.
3. Une fin nette ou qui donne envie de revoir : punchline, révélation, conclusion, ou une fin qui boucle avec le début.
4. Les sujets qui déclenchent des commentaires (opinion tranchée, débat, conseil concret, histoire perso, argent,
   réussite/échec, conflit) plutôt que les explications techniques.
Évite : les passages qui citent un élément visuel qu'on ne voit pas (« regardez ce graphique »),
les blagues internes, les passages trop dépendants de ce qui précède, les chevauchements entre clips.

Pour chaque clip, écris dans la langue de la vidéo :
- hook : texte affiché à l'écran pendant 3 s, 6 mots max, qui crée une question dans la tête du spectateur
  (pas de « Saviez-vous que… », trop usé ; pas d'emoji) ;
- title : titre de publication, 70 caractères max, intrigant mais honnête (pas de promesse mensongère) ;
- caption : 1 à 2 phrases qui donnent envie + une question pour faire commenter, puis 3 à 5 hashtags précis
  (sujet + personne + niche, pas de #fyp ni #viral) ;
- virality : note de 1 à 10, sois exigeant (7+ = vraiment fort).
Respecte strictement les règles de la campagne si elles sont données (mentions, hashtags obligatoires, interdits)."""

SCHEMA = {
    "type": "object",
    "properties": {
        "clips": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "start": {"type": "number", "description": "début en secondes"},
                    "end": {"type": "number", "description": "fin en secondes"},
                    "hook": {"type": "string"},
                    "title": {"type": "string"},
                    "caption": {"type": "string"},
                    "virality": {"type": "integer"},
                },
                "required": ["start", "end", "hook", "title", "caption", "virality"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["clips"],
    "additionalProperties": False,
}


def _compact(segments: list[dict]) -> str:
    return "\n".join(f"[{int(s['start'])}-{int(s['end'])}] {s['text']}" for s in segments)


def _snap(clip: dict, segments: list[dict]) -> dict:
    """Cale le début/la fin sur des débuts/fins de phrases pour ne pas couper un mot."""
    starts = [s["start"] for s in segments if s["start"] <= clip["start"] + 0.5]
    ends = [s["end"] for s in segments if s["end"] >= clip["end"] - 0.5]
    clip["start"] = max(starts) if starts else clip["start"]
    clip["end"] = min(ends) if ends else clip["end"]
    return clip


def find_highlights(segments: list[dict], *, video_title: str, campaign: dict, n: int,
                    min_s: int, max_s: int, model: str, effort: str) -> list[dict]:
    client = anthropic.Anthropic()
    rules = campaign.get("requirements") or "aucune"
    prompt = (
        f"Vidéo : {video_title}\nCampagne : {campaign['name']}\nRègles de la campagne : {rules}\n\n"
        f"Donne les {n} meilleurs clips de {min_s} à {max_s} secondes, du meilleur au moins bon.\n\n"
        f"Transcription ([début-fin] en secondes) :\n{_compact(segments)}"
    )
    response = client.beta.messages.create(
        model=model,
        max_tokens=16000,
        system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": prompt}],
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": SCHEMA}},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",  # si le modèle refuse, l'API relance automatiquement sur un modèle de secours
    )
    if response.stop_reason == "refusal":
        print("  ! L'IA a refusé cette vidéo, on passe.")
        return []
    text = next(b.text for b in response.content if b.type == "text")
    clips = json.loads(text)["clips"]
    u = response.usage
    print(f"  IA : {u.input_tokens} tokens lus, {u.output_tokens} écrits")

    good = []
    for c in clips:
        c = _snap(c, segments)
        length = c["end"] - c["start"]
        if length > max_s:
            c["end"] = c["start"] + max_s
        if c["end"] - c["start"] >= min_s * 0.8:
            good.append(c)
    return good[:n]
