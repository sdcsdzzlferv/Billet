"""Ligne de commande : python -m coloriage conte.txt --pages 8 --age 6-8 --sortie mon-livre/"""

import argparse
import logging
import sys
from pathlib import Path

from .agent import AgentColoriage
from .livre import exporter
from .prompts import NIVEAUX


def main() -> None:
    p = argparse.ArgumentParser(description="Transforme un conte en livre de coloriage (PDF + HTML + SVG).")
    p.add_argument("conte", help="Fichier texte du conte, ou - pour lire l'entrée standard")
    p.add_argument("--pages", type=int, default=8, help="Nombre de pages à colorier (défaut : 8)")
    p.add_argument("--age", choices=list(NIVEAUX), default="6-8", help="Tranche d'âge (défaut : 6-8)")
    p.add_argument("--sortie", type=Path, default=Path("livre"), help="Dossier de sortie")
    p.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"], default="high",
                   help="Effort de dessin du modèle (défaut : high)")
    args = p.parse_args()

    logging.basicConfig(level=logging.WARNING, format="%(levelname)s %(message)s")
    conte = sys.stdin.read() if args.conte == "-" else Path(args.conte).read_text(encoding="utf-8")
    if not conte.strip():
        sys.exit("Le conte est vide.")

    agent = AgentColoriage(effort_dessin=args.effort)
    livre = agent.creer_livre(conte, nb_pages=args.pages, age=args.age, progression=print)
    fichiers = exporter(livre, args.sortie)
    print(f"\nLivre « {livre.titre} » prêt :")
    for nom, chemin in fichiers.items():
        print(f"  {nom.upper():5} {chemin}")


if __name__ == "__main__":
    main()
