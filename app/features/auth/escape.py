"""Échappement HTML : à appliquer à toute donnée affichée (anti-XSS)."""

import html


def esc(value):
    return html.escape(str(value), quote=True)
