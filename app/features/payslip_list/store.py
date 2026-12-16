"""Bulletins : stockage, liste (actifs/archives), derniers consultés."""

import json

ANNEES_ARCHIVE = 5


def init(db):
    db.execute("""CREATE TABLE IF NOT EXISTS payslips (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL,
        periode TEXT NOT NULL,
        data TEXT NOT NULL,
        last_viewed REAL)""")


def add(db, user_id, data):
    cur = db.execute(
        "INSERT INTO payslips (user_id, periode, data) VALUES (?, ?, ?)",
        (user_id, data["periode"], json.dumps(data)),
    )
    db.commit()
    return cur.lastrowid


def get(db, user_id, pid):
    row = db.execute(
        "SELECT data FROM payslips WHERE id = ? AND user_id = ?", (pid, user_id)
    ).fetchone()
    if row is None:
        return None
    db.execute(
        "UPDATE payslips SET last_viewed = unixepoch('subsec') WHERE id = ?", (pid,)
    )
    db.commit()
    return json.loads(row[0])


def _limite(maintenant):
    annee, mois = maintenant.split("-")
    return f"{int(annee) - ANNEES_ARCHIVE:04d}-{mois}"


def lister(db, user_id, archives, maintenant):
    op = "<" if archives else ">="
    rows = db.execute(
        f"SELECT id, periode FROM payslips WHERE user_id = ? AND periode {op} ? "
        "ORDER BY periode DESC",
        (user_id, _limite(maintenant)),
    ).fetchall()
    return [{"id": i, "periode": p} for i, p in rows]


def recents(db, user_id, n=3):
    rows = db.execute(
        "SELECT id, periode FROM payslips WHERE user_id = ? AND last_viewed IS NOT NULL "
        "ORDER BY last_viewed DESC, id DESC LIMIT ?",
        (user_id, n),
    ).fetchall()
    return [{"id": i, "periode": p} for i, p in rows]
