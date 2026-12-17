"""Actions du compte : email, mot de passe, suppression (mot de passe actuel exigé)."""

import sqlite3

from app.features.auth import users


def _ok(db, uid, password):
    row = db.execute("SELECT email FROM users WHERE id = ?", (uid,)).fetchone()
    return row is not None and users.verify(db, row[0], password) == uid


def change_email(db, uid, password, email):
    if not _ok(db, uid, password):
        return "Mot de passe actuel incorrect"
    try:
        db.execute("UPDATE users SET email = ? WHERE id = ?", (email, uid))
        db.commit()
    except sqlite3.IntegrityError:
        return "Cet email est déjà utilisé"
    return "Email modifié"


def change_password(db, uid, password, new):
    if not _ok(db, uid, password):
        return "Mot de passe actuel incorrect"
    if len(new) < users.MIN_PWD:
        return f"Nouveau mot de passe trop court (minimum {users.MIN_PWD} caractères)"
    users.set_password(db, uid, new)
    return "Mot de passe modifié"


def delete(db, uid, password):
    if not _ok(db, uid, password):
        return "Mot de passe actuel incorrect"
    db.execute("DELETE FROM payslips WHERE user_id = ?", (uid,))
    db.execute("DELETE FROM users WHERE id = ?", (uid,))
    db.commit()
    return None
