"""Charge un utilisateur de démo et les bulletins de seeders/."""

import glob
import json
import os

from app.features.auth import users
from app.features.payslip_list import store
from app.main import DB

EMAIL, MOT_DE_PASSE = "demo@mymoney.fr", "demo-motdepasse"
SEEDERS = os.path.join(os.path.dirname(__file__), "..", "seeders", "*.json")


def charger(db):
    store.init(db)
    try:
        users.create(db, EMAIL, MOT_DE_PASSE)
    except ValueError:
        return None  # déjà chargé
    uid = db.execute("SELECT id FROM users WHERE email = ?", (EMAIL,)).fetchone()[0]
    for chemin in sorted(glob.glob(SEEDERS)):
        with open(chemin, encoding="utf-8") as f:
            store.add(db, uid, json.load(f))
    return uid


if __name__ == "__main__":
    ok = charger(users.connect(DB)) is not None
    print(f"{'Démo prête' if ok else 'Démo déjà chargée'} : {EMAIL} / {MOT_DE_PASSE}")
