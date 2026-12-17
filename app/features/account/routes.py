"""Route protégée /compte : formulaires email, mot de passe, suppression."""

from urllib.parse import quote

from app.features.account import actions
from app.features.auth import sessions
from app.features.auth.guard import protected
from app.features.layout.page import page

FORM = """<form method="post" autocomplete="off"><h2>{titre}</h2>
<input type="hidden" name="csrf" value="{csrf}">
<input type="hidden" name="action" value="{action}">
<label>Mot de passe actuel <input type="password" name="current"
 autocomplete="current-password" required></label>{champs}
<button onclick="return confirm('{question}')">{titre}</button></form>"""

FORMS = [
    (
        "Changer l'email",
        "email",
        '<label>Nouvel email <input type="email" name="value" '
        'autocomplete="off" required></label>',
        "Changer l\\'email ?",
    ),
    (
        "Changer le mot de passe",
        "password",
        "<label>Nouveau mot de passe (12 caractères minimum) "
        '<input type="password" name="value" minlength="12" '
        'autocomplete="new-password" required></label>',
        "Changer le mot de passe ?",
    ),
    ("Supprimer mon compte", "delete", "", "Supprimer définitivement le compte ?"),
]

FIL = [("Accueil", "/"), ("Mon compte", "")]


def _page(sid, msg):
    csrf = sessions.csrf(sid)
    forms = "".join(
        FORM.format(titre=t, csrf=csrf, action=a, champs=c, question=q)
        for t, a, c, q in FORMS
    )
    return page("Mon compte", "<h1>Mon compte</h1>" + forms, FIL, msg)


def _agir(ctx, uid, form):
    db, cur, val = ctx["db"], form.get("current", ""), form.get("value", "")
    action = form.get("action")
    if action == "email":
        return actions.change_email(db, uid, cur, val)
    if action == "password":
        return actions.change_password(db, uid, cur, val)
    if action == "delete":
        return actions.delete(db, uid, cur)
    return "Action inconnue"


@protected
def _compte(user, sid, ctx):
    form = ctx["form"]
    if not form:
        return _page(sid, ctx.get("msg", ""))
    if not sessions.check_csrf(sid, form.get("csrf", "")):
        return _page(sid, "Requête refusée")
    msg = _agir(ctx, user, form)
    if msg is None:  # compte supprimé
        sessions.destroy(sid)
        return {"redirect": "/connexion"}
    return {"redirect": "/compte?msg=" + quote(msg)}


def register(routes):
    routes["/compte"] = lambda ctx: _compte(ctx["sid"], ctx)
