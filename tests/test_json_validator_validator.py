import unittest
from app.features.json_validator import validator

OK = {
    "periode": "2026-11",
    "employeur": {"nom": "A", "siret": "12345678901234"},
    "salarie": {"nom": "M", "prenom": "C", "emploi": "V"},
    "brut_mensuel": 2400,
    "primes": [{"libelle": "P", "montant": 150}],
}


def avec(**modif):
    return {**OK, **modif}


class TestValidator(unittest.TestCase):
    def test_valide(self):
        self.assertEqual(validator.valider(OK), [])

    def test_periode_invalide(self):
        e = validator.valider(avec(periode="2026-13"))
        self.assertEqual(e[0]["champ"], "periode")

    def test_siret_invalide(self):
        e = validator.valider(avec(employeur={"nom": "A", "siret": "123"}))
        self.assertEqual(e[0]["champ"], "employeur.siret")

    def test_brut_negatif(self):
        e = validator.valider(avec(brut_mensuel=-5))
        self.assertEqual(e[0]["champ"], "brut_mensuel")

    def test_prime_invalide(self):
        e = validator.valider(avec(primes=[{"libelle": "P", "montant": -1}]))
        self.assertEqual(e[0]["champ"], "primes[0].montant")

    def test_champ_manquant(self):
        e = validator.valider({})
        self.assertGreater(len(e), 0)
