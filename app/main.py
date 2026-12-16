"""Main des fonctionnalités : découvre et charge chaque feature."""

import importlib
import os
from datetime import date
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer

from app.features.auth import users
from app.features.payslip_list import store

FEATURES = os.path.join(os.path.dirname(__file__), "features")
DB = os.path.join(os.path.dirname(__file__), "..", "data", "mymoney.db")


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


def contexte(cookie, db, now):
    jar = SimpleCookie(cookie)
    sid = jar["sid"].value if "sid" in jar else None
    return {"sid": sid, "db": db, "now": now}


def repondre(routes, chemin, ctx):
    if chemin in routes:
        corps = routes[chemin](ctx)
    else:
        prefixe, _, reste = chemin.rpartition("/")
        route = routes.get(prefixe + "/")
        if route is None or not reste:
            return 404, "Page introuvable"
        corps = route({**ctx, "id": reste})
    if corps is None:
        return 302, "/connexion"
    return (404, "Page introuvable") if corps == 404 else (200, corps)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        ctx = contexte(
            self.headers.get("Cookie", ""),
            self.server.db,
            date.today().strftime("%Y-%m"),
        )
        code, corps = repondre(self.server.routes, self.path, ctx)
        self.send_response(code)
        if code == 302:
            self.send_header("Location", corps)
            corps = ""
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(corps.encode("utf-8"))


if __name__ == "__main__":
    db = users.connect(DB)
    store.init(db)
    serveur = HTTPServer(("127.0.0.1", 8000), Handler)
    serveur.routes, serveur.db = charger_routes(), db
    print("MyMoney : http://127.0.0.1:8000")
    serveur.serve_forever()
