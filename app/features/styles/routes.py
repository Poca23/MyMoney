"""Sert les feuilles de style (route /styles/<fichier>.css)."""

import os

DOSSIER = os.path.join(os.path.dirname(__file__), "..", "..", "..", "styles")


def servir(ctx):
    nom = os.path.basename(ctx.get("id", "main.css"))
    chemin = os.path.join(DOSSIER, nom)
    if not nom.endswith(".css") or not os.path.isfile(chemin):
        return 404
    with open(chemin, encoding="utf-8") as f:
        return {"body": f.read(), "type": "text/css; charset=utf-8"}


def register(routes):
    routes["/styles/"] = servir
