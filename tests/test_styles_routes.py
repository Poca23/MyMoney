import unittest

from app.features.styles import routes


class TestStylesRoutes(unittest.TestCase):
    def setUp(self):
        self.table = {}
        routes.register(self.table)

    def test_sert_main_css(self):
        rep = self.table["/styles/"]({"id": "main.css"})
        self.assertIn("@import", rep["body"])
        self.assertEqual(rep["type"], "text/css; charset=utf-8")

    def test_fichier_inconnu_404(self):
        self.assertEqual(self.table["/styles/"]({"id": "nope.css"}), 404)

    def test_traversal_bloque(self):
        self.assertEqual(self.table["/styles/"]({"id": "../config/rates.json"}), 404)


if __name__ == "__main__":
    unittest.main()
