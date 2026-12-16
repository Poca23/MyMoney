"""Routes publiques : /connexion, /inscription, /deconnexion."""

from app.features.auth import sessions, throttle, users
from app.features.auth.escape import esc

FORM = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title><link rel="stylesheet" href="/styles/main.css"></head>
<body><main><h1>{titre}</h1>{msg}
<form method="post"><input type="hidden" name="csrf" value="{csrf}">
<label>Email <input type="email" name="email" required></label>
<label>Mot de passe <input type="password" name="password" required></label>
<button>{titre}</button></form><p>{lien}</p></main></body></html>"""


def _page(titre, lien, msg="", sid=None):
    sid, csrf = sessions.create(None) if sid is None else (sid, _csrf(sid))
    msg = f'<p role="alert">{esc(msg)}</p>' if msg else ""
    body = FORM.format(titre=titre, msg=msg, csrf=csrf, lien=lien)
    return {"body": body, "cookie": f"sid={sid}; HttpOnly; SameSite=Strict; Path=/"}


def _csrf(sid):
    return sessions.STORE[sid]["csrf"]


def _connexion(ctx):
    lien = '<a href="/inscription">Créer un compte</a>'
    form = ctx["form"]
    if not form:
        return _page("Connexion", lien)
    sid = ctx["sid"]
    if not sessions.check_csrf(sid, form.get("csrf", "")):
        return _page("Connexion", lien, "Requête refusée")
    email = form.get("email", "")
    if throttle.is_blocked(email):
        return _page("Connexion", lien, "Trop de tentatives, réessayez plus tard")
    uid = users.verify(ctx["db"], email, form.get("password", ""))
    if uid is None:
        throttle.fail(email)
        return _page("Connexion", lien, "Identifiants invalides", sid)
    throttle.success(email)
    sessions.destroy(sid)
    nouveau, _ = sessions.create(uid)
    cookie = f"sid={nouveau}; HttpOnly; SameSite=Strict; Path=/"
    return {"redirect": "/", "cookie": cookie}


def _inscription(ctx):
    lien = '<a href="/connexion">Déjà un compte ?</a>'
    form = ctx["form"]
    if not form:
        return _page("Inscription", lien)
    sid = ctx["sid"]
    if not sessions.check_csrf(sid, form.get("csrf", "")):
        return _page("Inscription", lien, "Requête refusée")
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
