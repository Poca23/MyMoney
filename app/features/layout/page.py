"""Mise en page commune : <html>, styles, fil d'Ariane, message, bouton œil."""

from app.features.auth.escape import esc

OK = ("Email modifié", "Mot de passe modifié")

OEIL = """<script>
document.querySelectorAll('input[type=password]').forEach(function (c) {{
  var b = document.createElement('button');
  b.type = 'button'; b.className = 'oeil'; b.textContent = 'Afficher';
  b.onclick = function () {{
    c.type = c.type === 'password' ? 'text' : 'password';
    b.textContent = c.type === 'password' ? 'Afficher' : 'Masquer';
  }};
  c.after(b);
}});
</script>"""

HTML = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title><link rel="stylesheet" href="/styles/main.css"></head>
<body><main>{fil}{msg}{corps}</main>""" + OEIL + "</body></html>"


def _fil(fil):
    if not fil:
        return ""
    liens = [f'<a href="{u}">{esc(t)}</a>' for t, u in fil[:-1]]
    liens.append(f"<span>{esc(fil[-1][0])}</span>")
    return f'<nav class="fil" aria-label="Fil d\'Ariane">{" › ".join(liens)}</nav>'


def page(titre, corps, fil=None, msg=""):
    classe = "ok" if msg in OK else "erreur"
    msg = f'<p class="{classe}" role="alert">{esc(msg)}</p>' if msg else ""
    return HTML.format(titre=esc(titre), fil=_fil(fil), msg=msg, corps=corps)
