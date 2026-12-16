"""Main des fonctionnalités : découvre et charge chaque feature."""

import importlib
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

FEATURES = os.path.join(os.path.dirname(__file__), "features")


def charger_routes():
    routes = {}
    for nom in sorted(os.listdir(FEATURES)):
        if os.path.isdir(os.path.join(FEATURES, nom)) and not nom.startswith("__"):
            module = (
                importlib.import_module(f"app.features.{nom}.routes")
                if os.path.exists(os.path.join(FEATURES, nom, "routes.py"))
                else None
            )
            if module:
                module.register(routes)
    return routes


def repondre(routes, chemin, ctx):
    if chemin not in routes:
        return 404, "Page introuvable"
    corps = routes[chemin](ctx)
    return (200, corps) if corps is not None else (302, "/connexion")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, corps = repondre(self.server.routes, self.path)
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(corps.encode("utf-8"))


if __name__ == "__main__":
    serveur = HTTPServer(("127.0.0.1", 8000), Handler)
    serveur.routes = charger_routes()
    print("MyMoney : http://127.0.0.1:8000")
    serveur.serve_forever()
