import json
import unittest

from app.features.export.routes import en_csv

with open("config/rates.json", encoding="utf-8") as f:
    RATES = json.load(f)

DATA = {"periode": "2026-10", "brut_mensuel": 3000, "primes": []}


class TestExport(unittest.TestCase):
    def test_bom_et_entete(self):
        csv = en_csv(DATA, RATES)
        self.assertTrue(csv.startswith("\ufeffCotisation;Base;Taux %"))

    def test_une_ligne_par_cotisation(self):
        csv = en_csv(DATA, RATES)
        n = len(RATES["cotisations"])
        self.assertEqual(len(csv.splitlines()), 1 + n + 2)

    def test_brut_present(self):
        self.assertIn("Brut;3000", en_csv(DATA, RATES))

    def test_point_virgule_neutralise(self):
        rates = {
            "plafond_securite_sociale_mensuel": 4000,
            "cotisations": [
                {
                    "code": "x",
                    "libelle": "a;b",
                    "base": "brut",
                    "part_salariale": 1,
                    "part_patronale": 1,
                }
            ],
        }
        self.assertIn("a,b;", en_csv(DATA, rates))
