"""Sessions serveur : identifiant opaque, jeton CSRF, ré-authentification à 1 h."""

import hmac
import secrets
import time

MAX_AGE = 3600  # secondes : au-delà, il faut se reconnecter
STORE = {}  # sid -> {"user": id, "csrf": jeton, "auth_at": date}


def create(user_id, now=None):
    sid, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
    STORE[sid] = {
        "user": user_id,
        "csrf": csrf,
        "auth_at": now if now is not None else time.time(),
    }
    return sid, csrf


def get(sid, now=None):
    s = STORE.get(sid)
    if s is None:
        return None
    if (now if now is not None else time.time()) - s["auth_at"] > MAX_AGE:
        del STORE[sid]
        return None
    return s["user"]


def check_csrf(sid, token):
    s = STORE.get(sid)
    return s is not None and hmac.compare_digest(s["csrf"], token)


def destroy(sid):
    STORE.pop(sid, None)


def csrf(sid):
    return STORE[sid]["csrf"]
