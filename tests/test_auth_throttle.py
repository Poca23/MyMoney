import unittest
from app.features.auth import throttle


class TestThrottle(unittest.TestCase):
    def setUp(self):
        throttle.FAILS.clear()

    def test_libre_au_depart(self):
        self.assertFalse(throttle.is_blocked("a@b.fr", now=0))

    def test_bloque_apres_5_echecs(self):
        for i in range(5):
            throttle.fail("a@b.fr", now=i)
        self.assertTrue(throttle.is_blocked("a@b.fr", now=10))

    def test_pas_bloque_a_4_echecs(self):
        for i in range(4):
            throttle.fail("a@b.fr", now=i)
        self.assertFalse(throttle.is_blocked("a@b.fr", now=10))

    def test_debloque_apres_15_min(self):
        for i in range(5):
            throttle.fail("a@b.fr", now=0)
        self.assertFalse(throttle.is_blocked("a@b.fr", now=901))

    def test_succes_remet_a_zero(self):
        for i in range(4):
            throttle.fail("a@b.fr", now=i)
        throttle.success("a@b.fr")
        throttle.fail("a@b.fr", now=10)
        self.assertFalse(throttle.is_blocked("a@b.fr", now=11))

    def test_identifiants_independants(self):
        for i in range(5):
            throttle.fail("a@b.fr", now=i)
        self.assertFalse(throttle.is_blocked("autre@b.fr", now=10))
