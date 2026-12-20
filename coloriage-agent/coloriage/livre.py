"""Mise en page : export PDF (A4, prêt à imprimer), HTML et dossier de SVG."""

from __future__ import annotations

import html
import io
from pathlib import Path

from reportlab.graphics import renderPDF
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas
from svglib.svglib import svg2rlg

from .models import Livre

MARGE = 1.5 * cm
POLICE = "Helvetica"
POLICE_GRAS = "Helvetica-Bold"


def _poser_svg(c: Canvas, svg: str, x: float, y: float, largeur: float, hauteur: float) -> None:
    dessin = svg2rlg(io.StringIO(svg))
    echelle = min(largeur / dessin.width, hauteur / dessin.height)
    dessin.scale(echelle, echelle)
    w, h = dessin.width * echelle, dessin.height * echelle
    renderPDF.draw(dessin, c, x + (largeur - w) / 2, y + (hauteur - h) / 2)


def _texte_centre(c: Canvas, texte: str, police: str, taille: float, y_haut: float, largeur: float) -> float:
    """Écrit un paragraphe centré à partir de y_haut ; renvoie le y sous le texte."""
    c.setFont(police, taille)
    lignes = simpleSplit(texte, police, taille, largeur)
    y = y_haut
    for ligne in lignes:
        y -= taille * 1.3
        c.drawCentredString(A4[0] / 2, y, ligne)
    return y


def exporter_pdf(livre: Livre, chemin: Path) -> Path:
    larg, haut = A4
    zone = larg - 2 * MARGE
    c = Canvas(str(chemin), pagesize=A4)
    c.setTitle(livre.titre)

    # Couverture
    bas_titre = _texte_centre(c, livre.titre, POLICE_GRAS, 30, haut - MARGE, zone)
    _poser_svg(c, livre.couverture_svg, MARGE, MARGE + 1 * cm, zone, bas_titre - MARGE - 1.6 * cm)
    c.setFont(POLICE, 10)
    c.drawCentredString(larg / 2, MARGE, "Mon livre de coloriage — Ce livre appartient à : ____________________")
    c.showPage()

    # Pages : dessin en haut, légende en bas
    for page in livre.pages:
        hauteur_legende = 4 * cm
        _poser_svg(c, page.svg, MARGE, MARGE + hauteur_legende, zone, haut - 2 * MARGE - hauteur_legende)
        _texte_centre(c, page.legende, POLICE, 14, MARGE + hauteur_legende - 0.4 * cm, zone)
        c.setFont(POLICE, 9)
        c.drawCentredString(larg / 2, MARGE / 2, str(page.numero))
        c.showPage()

    # Fin
    _texte_centre(c, "Fin", POLICE_GRAS, 40, haut / 2 + 20, zone)
    c.showPage()
    c.save()
    return chemin


def exporter_html(livre: Livre, chemin: Path) -> Path:
    e = html.escape
    pages = "\n".join(
        f'<section class="page">{p.svg}<p>{e(p.legende)}</p><small>{p.numero}</small></section>'
        for p in livre.pages
    )
    chemin.write_text(f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>{e(livre.titre)}</title>
<style>
  body {{ font-family: Georgia, serif; background:#eee; margin:0; }}
  .page {{ background:#fff; width:190mm; min-height:270mm; margin:10mm auto; padding:10mm;
          box-sizing:border-box; text-align:center; page-break-after:always; }}
  .page svg {{ width:100%; height:auto; max-height:210mm; }}
  h1 {{ font-size:28pt; }} p {{ font-size:15pt; line-height:1.4; }}
  @media print {{ body {{ background:none; }} .page {{ margin:0; }} }}
</style></head><body>
<section class="page"><h1>{e(livre.titre)}</h1>{livre.couverture_svg}</section>
{pages}
</body></html>""", encoding="utf-8")
    return chemin


def exporter(livre: Livre, dossier: Path) -> dict[str, Path]:
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / "svg").mkdir(exist_ok=True)
    (dossier / "svg" / "00-couverture.svg").write_text(livre.couverture_svg, encoding="utf-8")
    for p in livre.pages:
        (dossier / "svg" / f"{p.numero:02d}.svg").write_text(p.svg, encoding="utf-8")
    (dossier / "livre.json").write_text(livre.model_dump_json(indent=2), encoding="utf-8")
    return {
        "pdf": exporter_pdf(livre, dossier / "livre.pdf"),
        "html": exporter_html(livre, dossier / "livre.html"),
    }
