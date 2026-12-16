import unittest
from app.features.auth import sessions
from app.features.auth.guard import protected


@protected
def page(user, sid):
    return f"page de {user}"


class TestGuard(unittest.TestCase):
    def setUp(self):
        sessions.STORE.clear()

    def test_acces_avec_session(self):
        sid, _ = sessions.create(7)
        self.assertEqual(page(sid), "page de 7")

    def test_refus_sans_session(self):
        self.assertIsNone(page("inconnu"))

    def test_refus_session_vide(self):
        self.assertIsNone(page(None))

    def test_refus_session_expiree(self):
        sid, _ = sessions.create(7, now=0)  # créée en 1970 : expirée
        self.assertIsNone(page(sid))
