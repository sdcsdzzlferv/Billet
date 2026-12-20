"""Tests hors ligne : un faux client remplace l'API Anthropic."""

from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from coloriage import AgentColoriage, exporter
from coloriage.models import Personnage, PlanDuLivre, Scene
from coloriage.svg import SvgInvalide, nettoyer_svg

BON_SVG = """Voici :
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" onload="alert(1)">
<script>alert(1)</script><style>*{fill:red}</style><text x="1" y="1">Titre</text>
<image href="http://x/y.png"/><use href="http://evil/#a"/>
<rect x="0" y="0" width="800" height="800" fill="white"/>
<path d="M100 600 Q400 500 700 600 L700 800 L100 800 Z" fill="green" stroke="red" stroke-width="6"/>
<circle cx="400" cy="300" r="120" fill="#ff0000"/>
<circle cx="360" cy="280" r="8" fill="black"/>
<circle cx="440" cy="280" r="8" fill="black"/>
<path d="M350 350 Q400 390 450 350"/>
<polyline points="10,10 50,50 90,10"/>
<g transform="translate(600 150)"><ellipse rx="60" ry="30" fill="url(#grad)"/></g>
<rect x="150" y="380" width="100" height="150"/>
</svg> fin"""


def test_nettoyage():
    s = nettoyer_svg(BON_SVG)
    for interdit in ("script", "style", "text", "image", "onload", "red", "#ff0000", "url(", "evil", "green"):
        assert interdit not in s, interdit
    assert 'fill="none"' in s  # polyline sans fill
    assert 'width="800"' in s
    assert 'width="800" height="800" fill="white" stroke="none"' in s  # fond sans cadre


def test_svg_invalide():
    with pytest.raises(SvgInvalide):
        nettoyer_svg("pas de svg ici")
    with pytest.raises(SvgInvalide):
        nettoyer_svg("<svg><path></svg>")


class FauxFlux:
    def __init__(self, msg): self.msg = msg
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def get_final_message(self): return self.msg


class FauxClient:
    def __init__(self):
        self.appels_dessin = 0
        self.beta = NS(messages=NS(parse=self.parse, stream=self.stream))

    def parse(self, **kw):
        assert kw["fallbacks"] == "default"
        plan = PlanDuLivre(
            titre="Le Petit Chaperon rouge", resume="Une fillette, un loup.",
            personnages=[Personnage(nom="Chaperon", apparence="cape rouge")],
            couverture="La fillette dans la forêt",
            scenes=[Scene(legende=f"Légende {i} : « élan » à l'orée.", illustration=f"scène {i}") for i in range(4)],
        )
        return NS(stop_reason="end_turn", parsed_output=plan)

    def stream(self, **kw):
        self.appels_dessin += 1
        # Le tout premier dessin est raté : l'agent doit redemander.
        texte = "désolé" if self.appels_dessin == 1 else BON_SVG
        return FauxFlux(NS(stop_reason="end_turn", content=[NS(type="text", text=texte)]))


def test_livre_complet(tmp_path: Path):
    client = FauxClient()
    agent = AgentColoriage(client=client, paralleles=1)
    livre = agent.creer_livre("Il était une fois…", nb_pages=3, age="3-5")
    assert len(livre.pages) == 3
    assert client.appels_dessin == 5  # couverture (2 essais) + 3 pages
    fichiers = exporter(livre, tmp_path / "sortie")
    assert fichiers["pdf"].read_bytes()[:4] == b"%PDF"
    assert "Légende 1" in fichiers["html"].read_text(encoding="utf-8")
    assert len(list((tmp_path / "sortie" / "svg").glob("*.svg"))) == 4
