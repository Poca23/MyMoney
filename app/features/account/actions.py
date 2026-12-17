"""Actions du compte : email, mot de passe, suppression (mot de passe actuel exigé)."""

import sqlite3

from app.features.auth import users


def _verifie(db, uid, current):
    if not current:
        return "Saisissez le mot de passe actuel"
    row = db.execute("SELECT email FROM users WHERE id = ?", (uid,)).fetchone()
    if row is None or users.verify(db, row[0], current) != uid:
        return "Mot de passe actuel incorrect"
    return None


def change_email(db, uid, current, email):
    erreur = _verifie(db, uid, current)
    if erreur:
        return erreur
    try:
        db.execute("UPDATE users SET email = ? WHERE id = ?", (email, uid))
        db.commit()
    except sqlite3.IntegrityError:
        return "Cet email est déjà utilisé"
    return "Email modifié"


def change_password(db, uid, current, new):
    erreur = _verifie(db, uid, current)
    if erreur:
        return erreur
    if len(new) < users.MIN_PWD:
        return (
            f"Nouveau mot de passe trop court "
            f"({users.MIN_PWD} caractères minimum, vous en avez {len(new)})"
        )
    users.set_password(db, uid, new)
    return "Mot de passe modifié"


def delete(db, uid, current):
    erreur = _verifie(db, uid, current)
    if erreur:
        return erreur
    db.execute("DELETE FROM payslips WHERE user_id = ?", (uid,))
    db.execute("DELETE FROM users WHERE id = ?", (uid,))
    db.commit()
    return None
