"""Main des fonctionnalités : découvre et charge chaque feature."""

import importlib
import os
from datetime import date
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from app.features.auth import users
from app.features.payslip_list import store

FEATURES = os.path.join(os.path.dirname(__file__), "features")
DB = os.path.join(os.path.dirname(__file__), "..", "data", "mymoney.db")


def charger_routes():
    routes = {}
    for nom in sorted(os.listdir(FEATURES)):
        dossier = os.path.join(FEATURES, nom)
        if os.path.isdir(dossier) and not nom.startswith("__"):
            if os.path.exists(os.path.join(dossier, "routes.py")):
                importlib.import_module(f"app.features.{nom}.routes").register(routes)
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
    if corps == 404:
        return 404, "Page introuvable"
    if not isinstance(corps, dict):
        return 200, corps
    code, texte = (
        (302, corps["redirect"]) if "redirect" in corps else (200, corps["body"])
    )
    extra = (corps.get("cookie"), corps.get("type"))
    return (
        (code, texte) + extra[: 2 if extra[1] else 1]
        if extra[0] or extra[1]
        else (code, texte)
    )


class Handler(BaseHTTPRequestHandler):
    def _servir(self, form):
        chemin, _, query = self.path.partition("?")
        ctx = contexte(
            self.headers.get("Cookie", ""),
            self.server.db,
            date.today().strftime("%Y-%m"),
        )
        ctx["form"] = form
        ctx["msg"] = parse_qs(query).get("msg", [""])[0]
        code, corps, *extra = repondre(self.server.routes, chemin, ctx)
        cookie, type_ = (extra + [None, None])[:2]
        self.send_response(code)
        if code == 302:
            self.send_header("Location", corps)
            corps = ""
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.send_header("Content-Type", type_ or "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(corps.encode("utf-8"))

    def do_GET(self):
        self._servir({})

    def do_POST(self):
        taille = int(self.headers.get("Content-Length", 0))
        brut = self.rfile.read(taille).decode("utf-8")
        self._servir({k: v[0] for k, v in parse_qs(brut).items()})


if __name__ == "__main__":
    db = users.connect(DB)
    store.init(db)
    serveur = HTTPServer(("127.0.0.1", 8000), Handler)
    serveur.routes, serveur.db = charger_routes(), db
    print("MyMoney : http://127.0.0.1:8000")
    serveur.serve_forever()
