"""Pages HTML : liste (actifs/archives) et tableau de bord."""

from app.features.auth.escape import esc
from app.features.layout.page import page

ACCUEIL = ("Accueil", "/")


def _items(items):
    if not items:
        return "<p>Aucun bulletin.</p>"
    lis = "".join(
        f'<li><a href="/bulletins/{b["id"]}">{esc(b["periode"])}</a></li>'
        for b in items
    )
    return f"<ul>{lis}</ul>"


def liste(items, archives):
    titre = "Archives" if archives else "Mes bulletins"
    return page(titre, f"<h1>{titre}</h1>{_items(items)}", [ACCUEIL, (titre, "")])


def dashboard(recents):
    corps = (
        f"<h1>Tableau de bord</h1><h2>Derniers consultés</h2>{_items(recents)}"
        '<p><a href="/bulletins">Tous les bulletins</a> · '
        '<a href="/archives">Archives</a> · '
        '<a href="/compte">Mon compte</a> · '
        '<a href="/deconnexion">Déconnexion</a></p>'
    )
    return page("Tableau de bord", corps, [("Accueil", "")])
