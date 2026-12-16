import unittest

from app.features.auth import routes, sessions, throttle, users
from app.features.payslip_list import store


class TestAuthRoutes(unittest.TestCase):
    def setUp(self):
        sessions.STORE.clear()
        throttle.FAILS.clear()
        self.db = users.connect(":memory:")
        store.init(self.db)
        self.table = {}
        routes.register(self.table)

    def ctx(self, sid=None, form=None):
        return {"sid": sid, "db": self.db, "form": form or {}}

    def anonyme(self):
        sid, csrf = sessions.create(None)
        return sid, csrf

    def test_formulaire_connexion_contient_csrf(self):
        page = self.table["/connexion"](self.ctx())
        self.assertIn('name="csrf"', page["body"])

    def test_inscription_puis_connexion(self):
        sid, csrf = self.anonyme()
        form = {"email": "a@b.fr", "password": "motdepasse123", "csrf": csrf}
        rep = self.table["/inscription"](self.ctx(sid, form))
        self.assertEqual(rep["redirect"], "/connexion")
        sid, csrf = self.anonyme()
        form["csrf"] = csrf
        rep = self.table["/connexion"](self.ctx(sid, form))
        self.assertEqual(rep["redirect"], "/")
        self.assertIn("sid=", rep["cookie"])

    def test_mauvais_mot_de_passe_reaffiche_le_formulaire(self):
        users.create(self.db, "a@b.fr", "motdepasse123")
        sid, csrf = self.anonyme()
        form = {"email": "a@b.fr", "password": "faux", "csrf": csrf}
        rep = self.table["/connexion"](self.ctx(sid, form))
        self.assertIn("Identifiants invalides", rep["body"])

    def test_csrf_invalide_refuse(self):
        sid, _ = self.anonyme()
        form = {"email": "a@b.fr", "password": "x", "csrf": "faux"}
        rep = self.table["/connexion"](self.ctx(sid, form))
        self.assertIn("Requête refusée", rep["body"])

    def test_force_brute_bloque(self):
        users.create(self.db, "a@b.fr", "motdepasse123")
        for _ in range(5):
            sid, csrf = self.anonyme()
            form = {"email": "a@b.fr", "password": "faux", "csrf": csrf}
            self.table["/connexion"](self.ctx(sid, form))
        sid, csrf = self.anonyme()
        form = {"email": "a@b.fr", "password": "motdepasse123", "csrf": csrf}
        rep = self.table["/connexion"](self.ctx(sid, form))
        self.assertIn("Trop de tentatives", rep["body"])

    def test_deconnexion_detruit_la_session(self):
        uid = users.create(self.db, "a@b.fr", "motdepasse123") or 1
        sid, _ = sessions.create(uid)
        rep = self.table["/deconnexion"](self.ctx(sid))
        self.assertEqual(rep["redirect"], "/connexion")
        self.assertIsNone(sessions.get(sid))


if __name__ == "__main__":
    unittest.main()
