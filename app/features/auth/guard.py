"""Décorateur de route protégée : refuse sans session valide (ré-auth 1 h incluse)."""

import functools
from app.features.auth import sessions


def protected(view):
    @functools.wraps(view)
    def wrapper(sid, *args, **kwargs):
        user = sessions.get(sid) if sid else None
        if user is None:
            return None  # l'appelant redirigera vers la connexion
        return view(user, sid, *args, **kwargs)

    return wrapper
