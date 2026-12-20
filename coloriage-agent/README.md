# Agent « Conte → Livre de coloriage »

Agent IA qui lit un conte et produit un livre de coloriage illustré qui suit le récit :
une couverture, une page à colorier par scène (dessin au trait noir sur fond blanc) avec
la légende du conte en dessous, et une page « Fin ». Sorties : **PDF A4 prêt à imprimer**,
version **HTML**, et chaque dessin en **SVG**.

Tout passe par l'API Claude (`claude-opus-5-5`) : Claude découpe l'histoire puis dessine
chaque page directement en SVG vectoriel (aucun service d'images tiers).

## Fonctionnement

1. **Découpage du conte** (sortie structurée, Pydantic) : titre, résumé, fiche visuelle de
   chaque personnage, description de la couverture, et N scènes (légende + description du dessin).
   Les scènes effrayantes sont adoucies pour les enfants.
2. **Dessin** : chaque page est dessinée en SVG par Claude, en parallèle, avec la fiche des
   personnages pour qu'ils restent identiques d'une page à l'autre. Le niveau de détail et
   l'épaisseur des traits dépendent de l'âge choisi (3-5, 6-8, 9-12).
3. **Contrôle** : chaque SVG est nettoyé (scripts, textes, images, couleurs et dégradés
   supprimés ; remplissages forcés en blanc, traits en noir). Un SVG invalide ou trop pauvre
   est renvoyé à Claude avec l'erreur pour qu'il le refasse (3 essais).
4. **Mise en page** : PDF A4 (couverture avec « Ce livre appartient à… », pages numérotées), HTML imprimable.

Si un filtre de sécurité refuse une requête, l'API la relance automatiquement sur le modèle
de repli recommandé (`fallbacks: "default"`).

## Installation

```bash
cd coloriage-agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ant auth login        # ou : export ANTHROPIC_API_KEY=...
```

## Utilisation

Ligne de commande :

```bash
python -m coloriage exemples/le-petit-chaperon-rouge.txt --pages 8 --age 6-8 --sortie mon-livre
# → mon-livre/livre.pdf, mon-livre/livre.html, mon-livre/svg/*.svg, mon-livre/livre.json
```

Options : `--pages` (nombre de pages à colorier), `--age` (`3-5`, `6-8`, `9-12`),
`--effort` (`low` … `max`, qualité/temps du dessin), `--sortie`.

Interface web locale :

```bash
python web.py   # puis ouvrir http://127.0.0.1:5000, coller le conte, télécharger le PDF
```

En Python :

```python
from pathlib import Path
from coloriage import AgentColoriage, exporter

livre = AgentColoriage().creer_livre(texte_du_conte, nb_pages=10, age="3-5", progression=print)
exporter(livre, Path("mon-livre"))
```

## Coût et durée

Un livre de 8 pages = 1 appel de découpage + 9 dessins (couverture comprise). Chaque dessin
produit souvent 10 000 à 30 000 tokens de sortie (réflexion comprise) selon la complexité et l'effort :
comptez quelques minutes et, à titre indicatif, de l'ordre de 2 à 5 $ par livre au tarif Opus 5.5
(4 $ / 20 $ par million de tokens entrée / sortie). Ce sont des estimations, pas des mesures.
`--effort medium` réduit temps et coût.

## Tests

```bash
pip install pytest && python -m pytest -q tests
```

Les tests tournent hors ligne avec un faux client (nettoyage SVG, nouvel essai sur SVG invalide,
génération PDF/HTML).

## Limites

- Le PDF utilise la police Helvetica intégrée : parfait pour le français et les langues
  latines, mais les alphabets non latins (arabe, chinois…) demanderaient d'embarquer une police TTF.
- Les dessins SVG ont un style d'illustration vectorielle simple ; pour un rendu plus
  « dessiné à la main », on peut remplacer l'étape de dessin par un modèle d'images tiers
  en gardant le découpage et la mise en page.
