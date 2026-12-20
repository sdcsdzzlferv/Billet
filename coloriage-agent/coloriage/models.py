"""Structures de données du livre de coloriage."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Personnage(BaseModel):
    nom: str = Field(description="Nom du personnage tel qu'il apparaît dans le conte.")
    apparence: str = Field(
        description=(
            "Description visuelle précise et stable (silhouette, taille, vêtements, "
            "accessoires, coiffure, signes distinctifs) pour que le personnage soit "
            "dessiné de façon identique sur toutes les pages."
        )
    )


class Scene(BaseModel):
    legende: str = Field(
        description=(
            "Texte imprimé sous le dessin : 1 à 3 phrases courtes, fidèles au récit, "
            "dans la langue du conte."
        )
    )
    illustration: str = Field(
        description=(
            "Description du dessin à réaliser : moment de l'histoire, personnages présents "
            "et leur pose, décor, objets importants, cadrage (plan large / moyen / rapproché)."
        )
    )


class PlanDuLivre(BaseModel):
    titre: str = Field(description="Titre du livre de coloriage.")
    resume: str = Field(description="Résumé du conte en 2 phrases.")
    personnages: list[Personnage]
    couverture: str = Field(
        description="Description du dessin de couverture (personnages principaux dans le décor emblématique)."
    )
    scenes: list[Scene]


class Page(BaseModel):
    numero: int
    legende: str
    svg: str


class Livre(BaseModel):
    titre: str
    resume: str
    couverture_svg: str
    pages: list[Page]
