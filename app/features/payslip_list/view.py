"""Pages HTML : liste (actifs/archives) et tableau de bord."""

from app.features.auth.escape import esc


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
    return f"<h1>{titre}</h1>{_items(items)}"


def dashboard(recents):
    return (
        f"<h1>Tableau de bord</h1><h2>Derniers consultés</h2>{_items(recents)}"
        '<p><a href="/bulletins">Tous les bulletins</a> · '
        '<a href="/archives">Archives</a></p>'
    )
