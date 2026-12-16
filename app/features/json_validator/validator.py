import re


def _err(champ, valeur, message):
    return {"champ": champ, "valeur": valeur, "erreur": message}


def _texte(data, cle, champ, erreurs):
    v = data.get(cle) if isinstance(data, dict) else None
    if not isinstance(v, str) or not v.strip():
        erreurs.append(_err(champ, v, "texte non vide requis"))


def _nombre(v, minimum_exclu=False):
    ok = isinstance(v, (int, float)) and not isinstance(v, bool)
    return ok and (v > 0 if minimum_exclu else v >= 0)


def valider(data):
    erreurs = []
    p = data.get("periode")
    if not (isinstance(p, str) and re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", p)):
        erreurs.append(_err("periode", p, "format AAAA-MM requis"))
    emp = data.get("employeur", {})
    _texte(emp, "nom", "employeur.nom", erreurs)
    s = emp.get("siret") if isinstance(emp, dict) else None
    if not (isinstance(s, str) and re.fullmatch(r"\d{14}", s)):
        erreurs.append(_err("employeur.siret", s, "14 chiffres requis"))
    sal = data.get("salarie", {})
    for cle in ("nom", "prenom", "emploi"):
        _texte(sal, cle, "salarie." + cle, erreurs)
    b = data.get("brut_mensuel")
    if not _nombre(b, True):
        erreurs.append(_err("brut_mensuel", b, "nombre > 0 requis"))
    primes = data.get("primes", [])
    for i, pr in enumerate(primes if isinstance(primes, list) else []):
        _texte(pr, "libelle", f"primes[{i}].libelle", erreurs)
        m = pr.get("montant") if isinstance(pr, dict) else None
        if not _nombre(m):
            erreurs.append(_err(f"primes[{i}].montant", m, "nombre >= 0 requis"))
    return erreurs
