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


if __name__ == "__main__":
    unittest.main()
