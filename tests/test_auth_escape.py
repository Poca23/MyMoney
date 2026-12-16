import unittest
from app.features.auth.escape import esc

AMP = "\x26"  # le caractère « & », écrit ainsi pour éviter toute conversion au copier-coller


class TestEscape(unittest.TestCase):
    def test_script(self):
        self.assertEqual(esc("<script>"), AMP + "lt;script" + AMP + "gt;")

    def test_guillemets(self):
        self.assertEqual(esc("a\"b'c"), "a" + AMP + "quot;b" + AMP + "#x27;c")

    def test_esperluette(self):
        self.assertEqual(esc("a&b"), "a" + AMP + "amp;b")

    def test_non_texte(self):
        self.assertEqual(esc(12), "12")
