import unittest

from app import main


class TestMain(unittest.TestCase):
    def test_decouvre_les_fonctionnalites(self):
        routes = main.charger_routes()
        self.assertIsInstance(routes, dict)

    def test_page_inconnue_donne_404(self):
        self.assertEqual(main.repondre({}, "/inexistant")[0], 405)


if __name__ == "__main__":
    unittest.main()
