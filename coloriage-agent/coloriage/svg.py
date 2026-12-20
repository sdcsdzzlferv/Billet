"""Extraction, nettoyage et validation des SVG produits par le modèle.

Le SVG vient d'un modèle : on le traite comme une entrée non fiable. On ne garde que
des éléments de dessin connus, on supprime scripts / liens / styles, et on force un
rendu noir et blanc pour que la page reste coloriable.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

ELEMENTS_AUTORISES = {
    "svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "defs", "use",
}
ATTRIBUTS_AUTORISES = {
    "id", "d", "x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "ry", "width", "height",
    "points", "transform", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
    "stroke-miterlimit", "fill-rule", "viewBox", "href", "{http://www.w3.org/1999/xlink}href",
}
BLANCS = {"white", "#fff", "#ffffff", "none", "transparent"}
NOIRS = {"black", "#000", "#000000"}


class SvgInvalide(ValueError):
    pass


def extraire_svg(texte: str) -> str:
    m = re.search(r"<svg\b.*</svg>", texte, re.DOTALL | re.IGNORECASE)
    if not m:
        raise SvgInvalide("Aucun élément <svg>...</svg> trouvé dans la réponse.")
    return m.group(0)


def _nom_local(tag: str) -> str:
    return tag.split("}", 1)[-1]


def nettoyer_svg(source: str) -> str:
    """Renvoie un SVG sûr, noir et blanc, au format 800x800. Lève SvgInvalide sinon."""
    svg_txt = extraire_svg(source)
    try:
        racine = ET.fromstring(svg_txt)
    except ET.ParseError as e:
        raise SvgInvalide(f"XML invalide : {e}") from e
    if _nom_local(racine.tag) != "svg":
        raise SvgInvalide("La racine n'est pas <svg>.")

    ids = set()
    _nettoyer(racine, ids)
    _verifier_use(racine, ids)

    for el in racine.iter():
        # En SVG, une forme sans fill est remplie en NOIR : sur une page à colorier, on veut blanc.
        if _nom_local(el.tag) in {"polyline", "line"} and "fill" not in el.attrib:
            el.set("fill", "none")
        # Le rectangle de fond ne doit pas dessiner de cadre noir autour de la page.
        if _nom_local(el.tag) == "rect" and _est_fond(el):
            el.set("stroke", "none")

    # Tout le dessin passe dans un groupe qui fixe les valeurs par défaut (blanc / trait noir).
    groupe = ET.Element(f"{{{SVG_NS}}}g", {
        "fill": "white", "stroke": "black", "stroke-width": "4",
        "stroke-linecap": "round", "stroke-linejoin": "round",
    })
    for enfant in list(racine):
        racine.remove(enfant)
        groupe.append(enfant)
    racine.append(groupe)

    racine.attrib = {k: v for k, v in racine.attrib.items() if k == "viewBox"}
    racine.set("viewBox", racine.get("viewBox", "0 0 800 800"))
    racine.set("width", "800")
    racine.set("height", "800")

    nb_formes = sum(1 for el in racine.iter() if _nom_local(el.tag) not in {"svg", "g", "defs"})
    if nb_formes < 8:
        raise SvgInvalide(f"Dessin trop pauvre ({nb_formes} formes).")

    return ET.tostring(racine, encoding="unicode")


def _nettoyer(el: ET.Element, ids: set[str]) -> None:
    for enfant in list(el):
        if _nom_local(enfant.tag) not in ELEMENTS_AUTORISES:
            el.remove(enfant)
            continue
        _nettoyer(enfant, ids)

    for attr in list(el.attrib):
        if attr not in ATTRIBUTS_AUTORISES:
            del el.attrib[attr]
    if "id" in el.attrib:
        ids.add(el.attrib["id"])

    fill = el.get("fill")
    if fill is not None:
        f = fill.strip().lower()
        if f not in BLANCS | NOIRS:
            el.set("fill", "white")
        elif f == "transparent":
            el.set("fill", "none")
    stroke = el.get("stroke")
    if stroke is not None and stroke.strip().lower() not in {"none"}:
        el.set("stroke", "black")
    el.text = None


def _est_fond(rect: ET.Element) -> bool:
    try:
        return (
            float(rect.get("x", 0)) <= 0 and float(rect.get("y", 0)) <= 0
            and float(rect.get("width", 0)) >= 800 and float(rect.get("height", 0)) >= 800
        )
    except ValueError:
        return False


def _verifier_use(racine: ET.Element, ids: set[str]) -> None:
    """<use> n'a le droit de pointer que vers un id local."""
    for parent in racine.iter():
        for enfant in list(parent):
            if _nom_local(enfant.tag) != "use":
                continue
            ref = enfant.get("href") or enfant.get("{http://www.w3.org/1999/xlink}href") or ""
            if not ref.startswith("#") or ref[1:] not in ids:
                parent.remove(enfant)
