import unittest
from app.features.payslip_generator import calcul

RATES = {
    "plafond_securite_sociale_mensuel": 4005,
    "cotisations": [
        {
            "code": "a",
            "libelle": "A",
            "base": "brut",
            "part_salariale": 10,
            "part_patronale": 20,
        },
        {
            "code": "b",
            "libelle": "B",
            "base": "plafonnee",
            "part_salariale": 5,
            "part_patronale": 0,
        },
        {
            "code": "c",
            "libelle": "C",
            "base": "brut_98_25",
            "part_salariale": 10,
            "part_patronale": 0,
        },
    ],
}

DATA = {"brut_mensuel": 5000, "primes": [{"libelle": "P", "montant": 1000}]}


class TestCalcul(unittest.TestCase):
    def setUp(self):
        self.r = calcul.calculer(DATA, RATES)

    def test_brut_inclut_primes(self):
        self.assertEqual(self.r["brut"], 6000)

    def test_base_brut(self):
        self.assertEqual(self.r["lignes"][0]["salarial"], 600.0)
        self.assertEqual(self.r["lignes"][0]["patronal"], 1200.0)

    def test_base_plafonnee(self):
        self.assertEqual(self.r["lignes"][1]["salarial"], 200.25)

    def test_base_9825(self):
        self.assertEqual(self.r["lignes"][2]["salarial"], 589.5)

    def test_net_et_cout(self):
        self.assertEqual(self.r["net_avant_impot"], 4610.25)
        self.assertEqual(self.r["cout_employeur"], 7200.0)
