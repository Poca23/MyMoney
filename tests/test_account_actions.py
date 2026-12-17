import unittest
from app.features.account import actions
from app.features.auth import users
from app.features.payslip_list import store

PWD = "motdepasse-solide"


class TestAccount(unittest.TestCase):
    def setUp(self):
        self.db = users.connect(":memory:")
        store.init(self.db)
        users.create(self.db, "a@b.fr", PWD)
        self.uid = users.verify(self.db, "a@b.fr", PWD)

    def test_email_modifie(self):
        self.assertEqual(
            actions.change_email(self.db, self.uid, PWD, "c@d.fr"), "Email modifié"
        )
        self.assertEqual(users.verify(self.db, "c@d.fr", PWD), self.uid)

    def test_email_mauvais_mot_de_passe(self):
        msg = actions.change_email(self.db, self.uid, "faux", "c@d.fr")
        self.assertEqual(msg, "Mot de passe actuel incorrect")
        self.assertIsNotNone(users.verify(self.db, "a@b.fr", PWD))

    def test_email_deja_utilise(self):
        users.create(self.db, "c@d.fr", PWD)
        msg = actions.change_email(self.db, self.uid, PWD, "c@d.fr")
        self.assertEqual(msg, "Cet email est déjà utilisé")

    def test_mot_de_passe_modifie_meme_id(self):
        new = "nouveau-mot-de-passe"
        self.assertEqual(
            actions.change_password(self.db, self.uid, PWD, new), "Mot de passe modifié"
        )
        self.assertEqual(users.verify(self.db, "a@b.fr", new), self.uid)
        self.assertIsNone(users.verify(self.db, "a@b.fr", PWD))

    def test_mot_de_passe_trop_court(self):
        msg = actions.change_password(self.db, self.uid, PWD, "court")
        self.assertIn("trop court", msg)

    def test_mot_de_passe_actuel_faux(self):
        msg = actions.change_password(self.db, self.uid, "faux", "nouveau-mot-de-passe")
        self.assertEqual(msg, "Mot de passe actuel incorrect")

    def test_suppression_efface_compte_et_bulletins(self):
        store.add(self.db, self.uid, {"periode": "2026-01"})
        self.assertIsNone(actions.delete(self.db, self.uid, PWD))
        self.assertIsNone(users.verify(self.db, "a@b.fr", PWD))
        self.assertEqual(
            self.db.execute("SELECT COUNT(*) FROM payslips").fetchone()[0], 0
        )

    def test_suppression_refusee_mauvais_mot_de_passe(self):
        self.assertEqual(
            actions.delete(self.db, self.uid, "faux"), "Mot de passe actuel incorrect"
        )
        self.assertIsNotNone(users.verify(self.db, "a@b.fr", PWD))
