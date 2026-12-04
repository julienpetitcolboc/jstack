"""Projection de la consommation à la remise à zéro, par abonnement.

Coût C d'une configuration = somme pondérée des coûts de ses rôles (choisir.cout_par_fournisseur).
Coût de référence C_ref = coût supposé de la consommation passée (modeles.json, fixe pour la semaine : pas de
rétroaction du plan sur sa propre projection).
    B = part_fixe × C_ref  : consommation hors rôles (sessions, T3, usage direct)
    a = utilisé / ((C_ref + B) × temps écoulé)  : vitesse normalisée, moyenne depuis le début de la fenêtre
    projection = utilisé + a × (C + B) × temps restant
Monotone en C : cmax() donne le coût maximal admissible par abonnement."""
from choisir import DUREES, date

def projection(f, q, maintenant, c_plan, c_ref, part_fixe=0.3):
    if not q:
        return None
    lu = date(q["checkedAt"])
    pire = None
    for w in q["windows"]:
        if w["kind"] == "session":
            continue
        fin = date(w["resetsAt"])
        if fin <= lu:
            continue
        reste = (fin - lu).total_seconds() / 60
        ecoule = max(DUREES[w["kind"]] - reste, 1.0)
        B = part_fixe * c_ref
        if c_ref + B > 0:
            conso = w["usedPercent"] / ((c_ref + B) * ecoule) * (c_plan + B) * reste
        else:
            conso = w["usedPercent"] / ecoule * reste
        p = w["usedPercent"] + conso
        pire = p if pire is None else max(pire, p)
    return pire

def cmax(config, quotas, maintenant, cible):
    """Coût maximal par abonnement pour que la projection reste ≤ cible. 0 si pas de relevé ou déjà trop haut."""
    pf = config.get("part_fixe", 0.3)
    out = {}
    for f in config["abonnements_actifs"]:
        cref = config.get("reference_passee", {}).get(f, 0.0)
        g = lambda C, f=f, cref=cref: projection(f, quotas.get(f), maintenant, C, cref, pf)
        p0 = g(0.0)
        if p0 is None or p0 > cible:
            out[f] = 0.0
            continue
        lo, hi = 0.0, 1.0
        while hi < 1e6 and g(hi) <= cible:
            hi *= 2
        for _ in range(60):
            mid = (lo + hi) / 2
            if g(mid) <= cible:
                lo = mid
            else:
                hi = mid
        out[f] = lo
    return out
