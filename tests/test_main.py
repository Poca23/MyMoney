import unittest

from app import main


class TestMain(unittest.TestCase):
    def test_decouvre_les_fonctionnalites(self):
        routes = main.charger_routes()
        self.assertIsInstance(routes, dict)

    def test_page_inconnue_donne_404(self):
        self.assertEqual(main.repondre({}, "/inexistant", {})[0], 404)

    def test_page_ok(self):
        routes = {"/": lambda ctx: "<h1>Salut</h1>"}
        self.assertEqual(main.repondre(routes, "/", {}), (200, "<h1>Salut</h1>"))

    def test_sans_session_redirige_vers_connexion(self):
        routes = {"/": lambda ctx: None}
        self.assertEqual(main.repondre(routes, "/", {}), (302, "/connexion"))

    def test_contexte_lit_le_cookie_sid(self):
        from app.main import contexte

        ctx = contexte("sid=abc; autre=1", "DB", "2026-12")
        self.assertEqual(ctx, {"sid": "abc", "db": "DB", "now": "2026-12"})

    def test_contexte_sans_cookie(self):
        from app.main import contexte

        self.assertIsNone(contexte("", "DB", "2026-12")["sid"])

    def test_route_dynamique_par_prefixe(self):
        routes = {"/bulletins/": lambda ctx: "détail " + ctx["id"]}
        self.assertEqual(main.repondre(routes, "/bulletins/7", {}), (200, "détail 7"))

    def test_route_peut_rediriger_avec_cookie(self):
        routes = {"/x": lambda ctx: {"redirect": "/", "cookie": "sid=1"}}
        self.assertEqual(main.repondre(routes, "/x", {}), (302, "/", "sid=1"))


if __name__ == "__main__":
    unittest.main()
