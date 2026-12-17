"""Routes publiques : /connexion, /inscription, /deconnexion."""

from app.features.auth import sessions, throttle, users
from app.features.layout.page import page

FORM = """<h1>{titre}</h1>
<form method="post"><input type="hidden" name="csrf" value="{csrf}">
<label>Email <input type="email" name="email" autocomplete="username" required></label>
<label>Mot de passe <input type="password" name="password"
 autocomplete="{auto}" required></label>
<button>{titre}</button></form><p>{lien}</p>"""


def _page(titre, lien, msg="", sid=None):
    if sid not in sessions.STORE:
        sid, _ = sessions.create(None)
    auto = "current-password" if titre == "Connexion" else "new-password"
    corps = FORM.format(titre=titre, csrf=sessions.csrf(sid), lien=lien, auto=auto)
    body = page(titre, corps, [("Accueil", "/"), (titre, "")], msg)
    return {"body": body, "cookie": f"sid={sid}; HttpOnly; SameSite=Strict; Path=/"}


def _connexion(ctx):
    lien = '<a href="/inscription">Créer un compte</a>'
    form, sid = ctx["form"], ctx["sid"]
    if not form:
        return _page("Connexion", lien, sid=sid)
    if not sessions.check_csrf(sid, form.get("csrf", "")):
        return _page("Connexion", lien, "Requête refusée, réessayez", sid)
    email = form.get("email", "")
    if throttle.is_blocked(email):
        return _page(
            "Connexion", lien, "Trop de tentatives, réessayez dans 15 minutes", sid
        )
    uid = users.verify(ctx["db"], email, form.get("password", ""))
    if uid is None:
        throttle.fail(email)
        reste = throttle.remaining(email)
        return _page(
            "Connexion",
            lien,
            f"Identifiants invalides ({reste} essai(s) restant(s))",
            sid,
        )
    throttle.success(email)
    sessions.destroy(sid)
    nouveau, _ = sessions.create(uid)
    cookie = f"sid={nouveau}; HttpOnly; SameSite=Strict; Path=/"
    return {"redirect": "/", "cookie": cookie}


def _inscription(ctx):
    lien = '<a href="/connexion">Déjà un compte ?</a>'
    form, sid = ctx["form"], ctx["sid"]
    if not form:
        return _page("Inscription", lien, sid=sid)
    if not sessions.check_csrf(sid, form.get("csrf", "")):
        return _page("Inscription", lien, "Requête refusée, réessayez", sid)
    try:
        users.create(ctx["db"], form.get("email", ""), form.get("password", ""))
    except ValueError as e:
        return _page("Inscription", lien, str(e), sid)
    return {"redirect": "/connexion"}


def _deconnexion(ctx):
    sessions.destroy(ctx["sid"])
    return {"redirect": "/connexion"}


def register(routes):
    routes["/connexion"] = _connexion
    routes["/inscription"] = _inscription
    routes["/deconnexion"] = _deconnexion
