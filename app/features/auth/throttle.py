"""Anti-force brute : 5 échecs en 15 min bloquent l'identifiant."""

import time

MAX_FAILS = 5
WINDOW = 900  # secondes
FAILS = {}  # identifiant -> liste des dates d'échec


def _recent(key, now):
    FAILS[key] = [t for t in FAILS.get(key, []) if now - t <= WINDOW]
    return FAILS[key]


def fail(key, now=None):
    now = time.time() if now is None else now
    _recent(key, now).append(now)


def is_blocked(key, now=None):
    now = time.time() if now is None else now
    return len(_recent(key, now)) >= MAX_FAILS


def success(key):
    FAILS.pop(key, None)


def remaining(key, now=None):
    now = time.time() if now is None else now
    return MAX_FAILS - len(_recent(key, now))
