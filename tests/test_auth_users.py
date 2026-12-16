import unittest
from app.features.auth import users


class TestUsers(unittest.TestCase):
    def setUp(self):
        self.db = users.connect(":memory:")

    def test_creation_et_login_ok(self):
        users.create(self.db, "a@b.fr", "motdepasse-solide")
        self.assertIsNotNone(users.verify(self.db, "a@b.fr", "motdepasse-solide"))

    def test_mauvais_mot_de_passe(self):
        users.create(self.db, "a@b.fr", "motdepasse-solide")
        self.assertIsNone(users.verify(self.db, "a@b.fr", "faux"))

    def test_email_inconnu(self):
        self.assertIsNone(users.verify(self.db, "x@y.fr", "peu-importe"))

    def test_doublon_refuse(self):
        users.create(self.db, "a@b.fr", "motdepasse-solide")
        with self.assertRaises(ValueError):
            users.create(self.db, "a@b.fr", "autre-mot-de-passe")

    def test_mot_de_passe_trop_court(self):
        with self.assertRaises(ValueError):
            users.create(self.db, "a@b.fr", "court")

    def test_hash_pas_en_clair(self):
        users.create(self.db, "a@b.fr", "motdepasse-solide")
        h = self.db.execute("SELECT pwd_hash FROM users").fetchone()[0]
        self.assertNotIn("motdepasse-solide", h)
