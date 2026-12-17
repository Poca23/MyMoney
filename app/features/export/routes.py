"""Export CSV (compatible Excel) d'un bulletin : /export/<id>."""

import json

from app.features.auth.guard import protected
from app.features.payslip_generator.calcul import calculer
from app.features.payslip_list import store

ENTETE = ["Cotisation", "Base", "Taux %", "Salarial", "Patronal"]


def _ligne(l):
    cols = [l["libelle"], l["base"], l["taux_salarial"], l["salarial"], l["patronal"]]
    return ";".join(str(c).replace(";", ",") for c in cols)


def en_csv(data, rates):
    r = calculer(data, rates)
    corps = [";".join(ENTETE)] + [_ligne(l) for l in r["lignes"]]
    corps += [f"Brut;{r['brut']}", f"Net avant impôt;{r['net_avant_impot']}"]
    return "\ufeff" + "\n".join(corps)


@protected
def _export(user, sid, ctx):
    if not ctx["id"].isdigit():
        return 404
    data = store.get(ctx["db"], user, int(ctx["id"]))
    if data is None:
        return 404
    with open("config/rates.json", encoding="utf-8") as f:
        rates = json.load(f)
    return {"body": en_csv(data, rates), "type": "text/csv; charset=utf-8"}


def register(routes):
    routes["/export/"] = lambda ctx: _export(ctx["sid"], ctx)
