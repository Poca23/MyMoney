import unittest

from app.features.auth.escape import esc
from app.features.payslip_list import view


class TestView(unittest.TestCase):
    def test_liste_avec_lien_slug(self):
        html = view.liste([{"id": 12, "periode": "2026-10"}], archives=False)
        self.assertIn('href="/bulletins/12"', html)
        self.assertIn("2026-10", html)

    def test_liste_vide_message(self):
        self.assertIn("Aucun bulletin", view.liste([], archives=True))

    def test_titre_archives(self):
        self.assertIn("Archives", view.liste([], archives=True))

    def test_xss_echappe(self):
        brut = "<b>x</b>"
        html = view.liste([{"id": 1, "periode": brut}], archives=False)
        self.assertIn(esc(brut), html)
        self.assertNotIn(brut, html)

    def test_tableau_de_bord_liens(self):
        html = view.dashboard([{"id": 3, "periode": "2026-09"}])
        self.assertIn('href="/bulletins/3"', html)
        self.assertIn('href="/bulletins"', html)
        self.assertIn('href="/archives"', html)
