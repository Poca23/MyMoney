import sqlite3
import unittest

from app.features.auth import sessions
from app.features.payslip_list import routes, store

DATA = {"periode": "2026-10"}


class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        store.init(self.db)
        store.add(self.db, 1, DATA)
        self.sid, _ = sessions.create(1)
        self.ctx = {"sid": self.sid, "db": self.db, "now": "2026-12"}
        self.r = {}
        routes.register(self.r)

    def test_enregistre_trois_routes(self):
        self.assertEqual(set(self.r), {"/", "/bulletins", "/archives"})

    def test_liste_affiche_bulletin(self):
        self.assertIn("2026-10", self.r["/bulletins"](self.ctx))

    def test_archives_vide(self):
        self.assertIn("Aucun bulletin", self.r["/archives"](self.ctx))

    def test_dashboard_protege(self):
        self.ctx["sid"] = "faux"
        self.assertIsNone(self.r["/"](self.ctx))


if __name__ == "__main__":
    unittest.main()
