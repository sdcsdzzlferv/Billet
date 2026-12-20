"""L'agent : conte -> plan du livre -> une page à colorier SVG par scène."""

from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Callable

import anthropic

from .models import Livre, Page, PlanDuLivre
from .prompts import DEMANDE_DESSIN, NIVEAUX, SYSTEME_DESSIN, SYSTEME_PLAN
from .svg import SvgInvalide, nettoyer_svg

log = logging.getLogger(__name__)

MODELE = "claude-opus-5-5"
# Si le filtre de sécurité refuse une requête, l'API la relance sur le modèle de repli recommandé.
BETAS = ["server-side-fallback-2026-07-01"]


class RefusDuModele(RuntimeError):
    pass


class AgentColoriage:
    def __init__(
        self,
        client: anthropic.Anthropic | None = None,
        modele: str = MODELE,
        effort_plan: str = "high",
        effort_dessin: str = "high",
        paralleles: int = 4,
        essais_dessin: int = 3,
    ):
        self.client = client or anthropic.Anthropic()
        self.modele = modele
        self.effort_plan = effort_plan
        self.effort_dessin = effort_dessin
        self.paralleles = paralleles
        self.essais_dessin = essais_dessin

    # ---------- étape 1 : découpage du conte ----------
    def planifier(self, conte: str, nb_pages: int = 8, age: str = "6-8") -> PlanDuLivre:
        niveau = NIVEAUX[age]
        reponse = self.client.beta.messages.parse(
            model=self.modele,
            max_tokens=16000,
            betas=BETAS,
            fallbacks="default",
            output_config={"effort": self.effort_plan},
            system=SYSTEME_PLAN.format(nb_pages=nb_pages, niveau=niveau),
            messages=[{"role": "user", "content": f"<conte>\n{conte.strip()}\n</conte>"}],
            output_format=PlanDuLivre,
        )
        if reponse.stop_reason == "refusal":
            raise RefusDuModele(_explication(reponse))
        plan = reponse.parsed_output
        if plan is None:
            raise RuntimeError(f"Plan illisible (stop_reason={reponse.stop_reason}).")
        plan.scenes = plan.scenes[:nb_pages]
        return plan

    # ---------- étape 2 : dessin d'une page ----------
    def dessiner(self, plan: PlanDuLivre, quoi: str, description: str, age: str) -> str:
        personnages = "\n".join(f"- {p.nom} : {p.apparence}" for p in plan.personnages)
        demande = DEMANDE_DESSIN.format(
            titre=plan.titre, personnages=personnages, quoi=quoi, description=description
        )
        messages = [{"role": "user", "content": demande}]
        derniere_erreur = None
        for essai in range(1, self.essais_dessin + 1):
            with self.client.beta.messages.stream(
                model=self.modele,
                max_tokens=64000,
                betas=BETAS,
                fallbacks="default",
                output_config={"effort": self.effort_dessin},
                system=SYSTEME_DESSIN.format(niveau=NIVEAUX[age]),
                messages=messages,
            ) as flux:
                reponse = flux.get_final_message()
            if reponse.stop_reason == "refusal":
                raise RefusDuModele(_explication(reponse))
            texte = "".join(b.text for b in reponse.content if b.type == "text")
            try:
                return nettoyer_svg(texte)
            except SvgInvalide as e:
                derniere_erreur = e
                log.warning("%s : SVG rejeté (essai %d) : %s", quoi, essai, e)
                # On renvoie l'erreur au modèle pour qu'il corrige (historique en ajout seulement).
                messages = messages + [
                    {"role": "assistant", "content": reponse.content},
                    {"role": "user", "content": (
                        f"Ce SVG est inutilisable : {e}. Redonne la page complète, "
                        "uniquement le code SVG valide de <svg à </svg>."
                    )},
                ]
        raise RuntimeError(f"Impossible de dessiner {quoi} : {derniere_erreur}")

    # ---------- pipeline complet ----------
    def creer_livre(
        self,
        conte: str,
        nb_pages: int = 8,
        age: str = "6-8",
        progression: Callable[[str], None] = lambda _: None,
    ) -> Livre:
        if age not in NIVEAUX:
            raise ValueError(f"Âge inconnu : {age} (choix : {', '.join(NIVEAUX)})")
        progression("Lecture du conte et découpage en scènes…")
        plan = self.planifier(conte, nb_pages, age)
        progression(f"Plan prêt : « {plan.titre} », {len(plan.scenes)} pages. Dessin en cours…")

        taches = [("la couverture", plan.couverture)] + [
            (f"la page {i}", s.illustration) for i, s in enumerate(plan.scenes, 1)
        ]

        def travail(t):
            svg = self.dessiner(plan, t[0], t[1], age)
            progression(f"✓ {t[0]} dessinée")
            return svg

        with ThreadPoolExecutor(max_workers=self.paralleles) as pool:
            svgs = list(pool.map(travail, taches))

        return Livre(
            titre=plan.titre,
            resume=plan.resume,
            couverture_svg=svgs[0],
            pages=[
                Page(numero=i, legende=s.legende, svg=svg)
                for i, (s, svg) in enumerate(zip(plan.scenes, svgs[1:]), 1)
            ],
        )


def _explication(reponse) -> str:
    d = getattr(reponse, "stop_details", None)
    return f"Requête refusée par le modèle ({getattr(d, 'category', None)}): {getattr(d, 'explanation', '')}"
