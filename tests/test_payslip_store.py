import json
import unittest
from app.features.auth import users
from app.features.payslip_list import store

DATA = json.load(open("seeders/payslip-01.json"))


class TestStore(unittest.TestCase):
    def setUp(self):
        self.db = users.connect(":memory:")
        store.init(self.db)
        users.create(self.db, "a@b.fr", "motdepasse123")
        self.uid = users.verify(self.db, "a@b.fr", "motdepasse123")

    def test_ajoute_et_retrouve(self):
        pid = store.add(self.db, self.uid, DATA)
        self.assertEqual(store.get(self.db, self.uid, pid)["periode"], DATA["periode"])

    def test_isolation_entre_utilisateurs(self):
        pid = store.add(self.db, self.uid, DATA)
        self.assertIsNone(store.get(self.db, self.uid + 1, pid))

    def test_actifs_et_archives(self):
        store.add(self.db, self.uid, dict(DATA, periode="2026-11"))
        store.add(self.db, self.uid, dict(DATA, periode="2019-01"))
        self.assertEqual(
            [p["periode"] for p in store.lister(self.db, self.uid, False, "2026-12")],
            ["2026-11"],
        )
        self.assertEqual(
            [p["periode"] for p in store.lister(self.db, self.uid, True, "2026-12")],
            ["2019-01"],
        )

    def test_derniers_consultes(self):
        a = store.add(self.db, self.uid, dict(DATA, periode="2026-09"))
        b = store.add(self.db, self.uid, dict(DATA, periode="2026-10"))
        store.add(self.db, self.uid, dict(DATA, periode="2026-11"))
        store.get(self.db, self.uid, a)
        store.get(self.db, self.uid, b)
        self.assertEqual(
            [p["periode"] for p in store.recents(self.db, self.uid)],
            ["2026-10", "2026-09"],
        )


if __name__ == "__main__":
    unittest.main()
