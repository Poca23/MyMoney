"""Routes protégées : détail annoté (/bulletins/<id>) et aperçu (/apercu/<id>)."""

import json

from app.features.auth.guard import protected
from app.features.layout.page import page
from app.features.payslip_detail.render import render_detail
from app.features.payslip_list import store


def _charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def _donnees(user, ctx):
    if not ctx["id"].isdigit():
        return None
    data = store.get(ctx["db"], user, int(ctx["id"]))
    if data is None:
        return None
    return data, _charger("config/rates.json"), _charger("config/annotations.json")


@protected
def _detail(user, sid, ctx):
    d = _donnees(user, ctx)
    if d is None:
        return 404
    data, rates, notes = d
    fil = [("Accueil", "/"), ("Mes bulletins", "/bulletins"), (data["periode"], "")]
    corps = render_detail(data, rates, notes, ctx["id"])
    return page(f"Bulletin {data['periode']}", corps, fil)


@protected
def _apercu(user, sid, ctx):
    d = _donnees(user, ctx)
    if d is None:
        return 404
    data, rates, notes = d
    corps = (
        render_detail(data, rates, notes)
        + '<p class="actions"><button type="button" onclick="window.print()">Imprimer / PDF</button></p>'
    )
    return page(f"Aperçu {data['periode']}", corps, [])


def register(routes):
    routes["/bulletins/"] = lambda ctx: _detail(ctx["sid"], ctx)
    routes["/apercu/"] = lambda ctx: _apercu(ctx["sid"], ctx)
