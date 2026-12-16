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


if __name__ == "__main__":
    unittest.main()
