"""Petite interface web : coller un conte, récupérer le livre de coloriage en PDF.

Lancer : python web.py  puis ouvrir http://127.0.0.1:5000
"""

import tempfile
import uuid
from pathlib import Path

from flask import Flask, abort, render_template_string, request, send_file

from coloriage import AgentColoriage, exporter
from coloriage.prompts import NIVEAUX

app = Flask(__name__)
DOSSIER = Path(tempfile.gettempdir()) / "livres-coloriage"
agent = AgentColoriage()

PAGE = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Conte → Coloriage</title>
<style>body{font-family:system-ui;max-width:760px;margin:40px auto;padding:0 16px}
textarea{width:100%;height:300px;font:inherit}button{padding:10px 20px;font-size:16px}
.apercu svg{width:240px;height:240px;border:1px solid #ccc;margin:4px}</style></head><body>
<h1>Transformer un conte en livre de coloriage</h1>
<form method="post" onsubmit="this.querySelector('button').disabled=true;this.querySelector('button').textContent='Création en cours (quelques minutes)…'">
<textarea name="conte" placeholder="Colle ici le texte du conte…" required>{{ conte }}</textarea>
<p>Pages : <input type="number" name="pages" min="1" max="24" value="{{ pages }}">
Âge : <select name="age">{% for a in ages %}<option {{ 'selected' if a == age }}>{{ a }}</option>{% endfor %}</select>
<button>Créer le livre</button></p></form>
{% if erreur %}<p style="color:#b00">{{ erreur }}</p>{% endif %}
{% if livre %}<h2>{{ livre.titre }}</h2>
<p><a href="/livre/{{ id }}/livre.pdf">Télécharger le PDF</a> · <a href="/livre/{{ id }}/livre.html">Version HTML</a></p>
<div class="apercu">{{ livre.couverture_svg|safe }}{% for p in livre.pages %}{{ p.svg|safe }}{% endfor %}</div>{% endif %}
</body></html>"""


@app.route("/", methods=["GET", "POST"])
def accueil():
    ctx = {"conte": "", "pages": 8, "age": "6-8", "ages": list(NIVEAUX), "livre": None, "erreur": None, "id": None}
    if request.method == "POST":
        ctx.update(conte=request.form["conte"], pages=max(1, min(24, int(request.form.get("pages", 8)))),
                   age=request.form.get("age", "6-8"))
        try:
            livre = agent.creer_livre(ctx["conte"], ctx["pages"], ctx["age"])
            ctx["id"] = uuid.uuid4().hex
            exporter(livre, DOSSIER / ctx["id"])
            ctx["livre"] = livre  # SVG déjà nettoyés par coloriage.svg.nettoyer_svg
        except Exception as e:  # noqa: BLE001 - affiché à l'utilisateur
            ctx["erreur"] = f"Échec : {e}"
    return render_template_string(PAGE, **ctx)


@app.route("/livre/<id>/<nom>")
def fichier(id, nom):
    if not id.isalnum() or nom not in {"livre.pdf", "livre.html"}:
        abort(404)
    chemin = DOSSIER / id / nom
    if not chemin.exists():
        abort(404)
    return send_file(chemin)


if __name__ == "__main__":
    app.run(debug=False)
