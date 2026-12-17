"""Route protégée : détail annoté d'un bulletin (/bulletins/<id>)."""

import json

from app.features.auth.guard import protected
from app.features.layout.page import page
from app.features.payslip_detail.render import render_detail
from app.features.payslip_list import store


def _charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


@protected
def _detail(user, sid, ctx):
    if not ctx["id"].isdigit():
        return 404
    data = store.get(ctx["db"], user, int(ctx["id"]))
    if data is None:
        return 404
    rates = _charger("config/rates.json")
    notes = _charger("config/annotations.json")
    fil = [("Accueil", "/"), ("Mes bulletins", "/bulletins"), (data["periode"], "")]
    return page(f"Bulletin {data['periode']}", render_detail(data, rates, notes), fil)


def register(routes):
    routes["/bulletins/"] = lambda ctx: _detail(ctx["sid"], ctx)
