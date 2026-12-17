"""Utilisateurs : création, vérification. SQLite + scrypt (stdlib)."""

import hashlib
import hmac
import secrets
import sqlite3

MIN_PWD = 10


def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        email TEXT UNIQUE NOT NULL,
        pwd_hash TEXT NOT NULL)""")
    return db


def _hash(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()


def create(db, email, password):
    if len(password) < MIN_PWD:
        raise ValueError(f"Mot de passe trop court (minimum {MIN_PWD} caractères)")
    salt = secrets.token_bytes(16)
    stored = salt.hex() + ":" + _hash(password, salt)
    try:
        db.execute("INSERT INTO users (email, pwd_hash) VALUES (?, ?)", (email, stored))
        db.commit()
    except sqlite3.IntegrityError:
        raise ValueError("Cet email est déjà utilisé")


def verify(db, email, password):
    row = db.execute(
        "SELECT id, pwd_hash FROM users WHERE email = ?", (email,)
    ).fetchone()
    if row is None:
        return None
    salt_hex, expected = row[1].split(":")
    given = _hash(password, bytes.fromhex(salt_hex))
    return row[0] if hmac.compare_digest(given, expected) else None


def set_password(db, uid, password):
    salt = secrets.token_bytes(16)
    stored = salt.hex() + ":" + _hash(password, salt)
    db.execute("UPDATE users SET pwd_hash = ? WHERE id = ?", (stored, uid))
    db.commit()
