def _base(type_base, brut, plafond):
    if type_base == "plafonnee":
        return min(brut, plafond)
    if type_base == "brut_98_25":
        return brut * 0.9825
    return brut


def calculer(data, rates):
    brut = data["brut_mensuel"] + sum(p["montant"] for p in data.get("primes", []))
    plafond = rates["plafond_securite_sociale_mensuel"]
    lignes = []
    for c in rates["cotisations"]:
        base = _base(c["base"], brut, plafond)
        lignes.append(
            {
                "code": c["code"],
                "libelle": c["libelle"],
                "base": round(base, 2),
                "taux_salarial": c["part_salariale"],
                "taux_patronal": c["part_patronale"],
                "salarial": round(base * c["part_salariale"] / 100, 2),
                "patronal": round(base * c["part_patronale"] / 100, 2),
            }
        )
    sal = sum(l["salarial"] for l in lignes)
    pat = sum(l["patronal"] for l in lignes)
    return {
        "brut": brut,
        "lignes": lignes,
        "total_salarial": round(sal, 2),
        "total_patronal": round(pat, 2),
        "net_avant_impot": round(brut - sal, 2),
        "cout_employeur": round(brut + pat, 2),
    }
