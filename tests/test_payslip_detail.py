import json
import unittest
from app.features.payslip_detail.render import render_detail
from app.features.auth.escape import esc

RATES = json.load(open("config/rates.json"))
NOTES = json.load(open("config/annotations.json"))
DATA = json.load(open("seeders/payslip-01.json"))


class TestDetail(unittest.TestCase):
    def test_contient_le_salarie_et_le_net(self):
        html = render_detail(DATA, RATES, NOTES)
        self.assertIn("Claire", html)
        self.assertIn("Net avant impôt", html)

    def test_contient_les_annotations(self):
        html = render_detail(DATA, RATES, NOTES)
        for cle in NOTES:
            self.assertIn(esc(NOTES[cle]), html)

    def test_echappe_les_donnees(self):
        piege = dict(DATA, salarie=dict(DATA["salarie"], nom="<script>x</script>"))
        html = render_detail(piege, RATES, NOTES)
        self.assertNotIn("<script>x", html)

    def test_boutons_export_si_id(self):
        html = render_detail({**DATA, "id": 7}, RATES, NOTES)
        self.assertIn('href="/export/7"', html)
        self.assertIn("window.print()", html)

    def test_boutons_si_id(self):
        html = render_detail(DATA, RATES, NOTES, 7)
        self.assertIn('href="/apercu/7"', html)
        self.assertIn('href="/export/7"', html)
        self.assertIn("window.print()", html)

    def test_pas_de_boutons_sans_id(self):
        self.assertNotIn("window.print()", render_detail(DATA, RATES, NOTES))


if __name__ == "__main__":
    unittest.main()
