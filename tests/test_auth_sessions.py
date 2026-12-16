import unittest
from app.features.auth import sessions


class TestSessions(unittest.TestCase):
    def setUp(self):
        sessions.STORE.clear()

    def test_session_valide(self):
        sid, _ = sessions.create(1, now=1000)
        self.assertEqual(sessions.get(sid, now=1500), 1)

    def test_session_inconnue(self):
        self.assertIsNone(sessions.get("inconnu", now=0))

    def test_reauth_apres_1h(self):
        sid, _ = sessions.create(1, now=0)
        self.assertIsNone(sessions.get(sid, now=3601))
        self.assertIsNone(sessions.get(sid, now=10))  # supprimée définitivement

    def test_encore_valide_a_1h_pile(self):
        sid, _ = sessions.create(1, now=0)
        self.assertEqual(sessions.get(sid, now=3600), 1)

    def test_csrf_ok(self):
        sid, token = sessions.create(1, now=0)
        self.assertTrue(sessions.check_csrf(sid, token))

    def test_csrf_faux(self):
        sid, _ = sessions.create(1, now=0)
        self.assertFalse(sessions.check_csrf(sid, "faux"))

    def test_csrf_session_inconnue(self):
        self.assertFalse(sessions.check_csrf("inconnu", "x"))

    def test_destroy(self):
        sid, _ = sessions.create(1, now=0)
        sessions.destroy(sid)
        self.assertIsNone(sessions.get(sid, now=1))
