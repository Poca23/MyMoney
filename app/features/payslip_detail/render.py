"""Détail annoté d'un bulletin : HTML avec une explication par terme."""

from app.features.auth.escape import esc
from app.features.payslip_generator.calcul import calculer


def _note(notes, cle):
    return f'<small class="note">{esc(notes[cle])}</small>'


def _ligne(l, notes):
    return (
        f"<tr><td>{esc(l['libelle'])}</td>"
        f"<td>{l['base']:.2f}</td><td>{l['taux_salarial']}</td>"
        f"<td>{l['salarial']:.2f}</td><td>{l['patronal']:.2f}</td></tr>"
    )


def _entete(notes):
    titres = [
        ("Cotisation", None),
        ("Base", "base"),
        ("Taux %", "taux"),
        ("Salarial", "salarial"),
        ("Patronal", "patronal"),
    ]
    cellules = "".join(f"<th>{t}{_note(notes, k) if k else ''}</th>" for t, k in titres)
    return f"<tr>{cellules}</tr>"


def _bloc(titre, valeur, cle, notes):
    return f"<p><strong>{titre} : {valeur:.2f} €</strong>{_note(notes, cle)}</p>"


def _actions(id_):
    if id_ is None:
        return ""
    n = int(id_)
    return (
        '<p class="actions">'
        f'<a href="/apercu/{n}" target="_blank" rel="noopener">Aperçu</a> '
        '<button type="button" onclick="window.print()">Imprimer / PDF</button> '
        f'<a href="/export/{n}" download="bulletin-{n}.csv">Excel (CSV)</a>'
        "</p>"
    )


def render_detail(data, rates, notes, id_=None):
    r = calculer(data, rates)
    s, e = data["salarie"], data["employeur"]
    lignes = "".join(_ligne(l, notes) for l in r["lignes"])
    return (
        f'<article class="payslip">'
        f"<h1>Bulletin {esc(data['periode'])}</h1>"
        f"<p>{esc(e['nom'])} - {esc(s['prenom'])} {esc(s['nom'])} ({esc(s['emploi'])})</p>"
        f"{_bloc('Brut', r['brut'], 'brut', notes)}"
        f"<table>{_entete(notes)}{lignes}</table>"
        f"{_bloc('Total salarial', r['total_salarial'], 'total_salarial', notes)}"
        f"{_bloc('Net avant impôt', r['net_avant_impot'], 'net_avant_impot', notes)}"
        f"{_bloc('Coût employeur', r['cout_employeur'], 'cout_employeur', notes)}"
        f"{_actions(id_)}"
        f"</article>"
    )
