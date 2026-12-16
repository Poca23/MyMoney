import json
import unittest
from pathlib import Path
from app.features.json_validator import validator

SEEDERS = Path(__file__).resolve().parent.parent / "seeders"


class TestSeeders(unittest.TestCase):
    def test_au_moins_un_seed(self):
        self.assertTrue(list(SEEDERS.glob("*.json")))

    def test_tous_les_seeds_sont_valides(self):
        for fichier in sorted(SEEDERS.glob("*.json")):
            with self.subTest(seed=fichier.name):
                erreurs = validator.valider(json.loads(fichier.read_text()))
                self.assertEqual(erreurs, [], f"{fichier.name} : {erreurs}")
