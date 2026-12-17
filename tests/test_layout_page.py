import unittest
from app.features.layout.page import page


class TestPage(unittest.TestCase):
    def test_contient_titre_et_corps(self):
        html = page("Titre", "<p>Corps</p>")
        self.assertIn("<title>Titre</title>", html)
        self.assertIn("<p>Corps</p>", html)

    def test_echappe_le_titre(self):
        html = page("<script>x</script>", "")
        self.assertNotIn("<script>x", html)

    def test_message_erreur_echappe(self):
        html = page("T", "", msg="<b>mal</b>")
        self.assertIn('class="erreur"', html)
        self.assertNotIn("<b>mal", html)

    def test_message_ok(self):
        self.assertIn('class="ok"', page("T", "", msg="Email modifié"))

    def test_fil_d_ariane(self):
        html = page("T", "", fil=[("Accueil", "/"), ("Page", "/p")])
        self.assertIn('<a href="/">Accueil</a>', html)
        self.assertIn("<span>Page</span>", html)

    def test_sans_fil_ni_message(self):
        html = page("T", "")
        self.assertNotIn('class="fil"', html)
        self.assertNotIn('role="alert"', html)


if __name__ == "__main__":
    unittest.main()
