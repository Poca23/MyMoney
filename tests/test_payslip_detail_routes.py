import json
import unittest

from app.features.auth import sessions, users
from app.features.payslip_detail import routes
from app.features.payslip_list import store

SEED = "seeders/payslip-01.json"


class TestDetailRoute(unittest.TestCase):
    def setUp(self):
        self.db = users.connect(":memory:")
        store.init(self.db)
        users.create(self.db, "a@b.fr", "motdepasse123")
        self.uid = users.verify(self.db, "a@b.fr", "motdepasse123")
        self.sid, _ = sessions.create(self.uid)
        with open(SEED, encoding="utf-8") as f:
            self.pid = store.add(self.db, self.uid, json.load(f))
        self.table = {}
        routes.register(self.table)

    def appeler(self, pid, sid=None):
        ctx = {"sid": sid or self.sid, "db": self.db, "id": pid}
        return self.table["/bulletins/"](ctx)

    def test_affiche_le_detail(self):
        self.assertIn("<article", self.appeler(str(self.pid)))

    def test_id_invalide_donne_404(self):
        self.assertEqual(self.appeler("abc"), 404)

    def test_bulletin_inconnu_donne_404(self):
        self.assertEqual(self.appeler("999"), 404)

    def test_sans_session_redirige(self):
        self.assertIsNone(self.appeler(str(self.pid), sid="faux"))
