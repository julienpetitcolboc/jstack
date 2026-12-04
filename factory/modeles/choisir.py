#!/usr/bin/env python3
"""Choisit modèle + effort par rôle, sous contrainte de quota.
Usage : choisir.py quotas.json [autres-quotas.json...] [--recalcul]
Coût pondéré d'une tâche = coût AA par tâche × prix de l'abonnement / valeur API mensuelle × poids du rôle.
Contrainte : la projection de chaque abonnement (budget.py) reste ≤ cible_pct (modeles.json).
Objectif : score pondéré maximal, puis coût minimal. Recherche exacte (rôles × options du front de Pareto)."""
import json, sys, pathlib
from datetime import datetime, timezone, timedelta

DUREES = {"session": 300, "weekly": 10080, "monthly": 43200}
date = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00"))
iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds")
ROLES = ("code", "relecture", "planification_decision", "chef_de_chantier", "orchestrateur")

def fusion(listes):
    q = {}
    for d in listes:
        for f, v in d.items():
            if v and (f not in q or date(v["checkedAt"]) > date(q[f]["checkedAt"])):
                q[f] = v
    return q

def etat(q, maintenant, max_age):
    """(texte, rythme ; None si épuisé). Affichage et détection d'épuisement uniquement."""
    if not q:
        return "quota inconnu", 1.0
    rythme = 1.0
    for w in q["windows"]:
        fin = date(w["resetsAt"])
        if fin <= maintenant:
            continue
        if w["usedPercent"] >= 100:
            return "épuisé", None
        if w["kind"] != "session":
            ecoule = 1 - (fin - date(q["checkedAt"])).total_seconds() / 60 / DUREES[w["kind"]]
            rythme = max(rythme, w["usedPercent"] / 100 / max(ecoule, 0.1))
    vieux = maintenant - date(q["checkedAt"]) > timedelta(hours=max_age)
    return f"rythme x{rythme:.2f}" + (" (lecture périmée)" if vieux else ""), rythme

def options(config, aa, etats):
    for f, a in config["abonnements_actifs"].items():
        if etats[f][1] is None:
            continue
        for modele, slug in a["modeles"].items():
            valeur = aa["go"].get(modele) if a["valeur_api_mois"] == "go" else a["valeur_api_mois"]
            for effort in a["efforts"]:
                s = aa["scores"].get(slug if effort == "max" else f"{slug}-{effort}")
                if s and valeur and s[1] <= valeur * config.get("max_part_du_mois", 0.05):
                    yield {"fournisseur": f, "modele": modele, "effort": effort, "option": a["option_effort"],
                           "score": s[0], "cout": s[1] * a["prix"] / valeur}

def candidats(config, opts, role):
    """Options admissibles pour un rôle, dominées retirées dans chaque abonnement (coût, score)."""
    orc = config.get("orchestrateur", {})
    pool = [o for o in opts if role != "orchestrateur" or o["modele"] in orc.get("modeles", [])]
    out = []
    for f in config["abonnements_actifs"]:
        best = -1.0
        for o in sorted((o for o in pool if o["fournisseur"] == f), key=lambda o: (o["cout"], -o["score"])):
            if o["score"] > best:
                out.append(o)
                best = o["score"]
    return sorted(out, key=lambda o: -o["score"])

def cout_par_fournisseur(config, choix):
    """Coût pondéré d'une configuration, par abonnement."""
    poids = config.get("poids_roles", {})
    total = {}
    for r, o in (choix or {}).items():
        if o:
            total[o["fournisseur"]] = total.get(o["fournisseur"], 0.0) + poids.get(r, 1.0) * o["cout"]
    return total

def choisir(config, aa, quotas, maintenant, cmax):
    """Renvoie (états, choix par rôle, faisable). faisable False : aucune combinaison ne tient cmax ;
    choix alors au moindre coût, à revoir."""
    etats = {f: etat(quotas.get(f), maintenant, config["max_age_heures"]) for f in config["abonnements_actifs"]}
    opts = list(options(config, aa, etats))
    poids = config.get("poids_roles", {})
    cands = {r: candidats(config, opts, r) for r in ROLES}
    recherche = [r for r in ROLES if cands[r]]
    complet = all(cands[r] for r in ROLES if r != "orchestrateur")
    reste = [0.0] * (len(recherche) + 1)
    for i in range(len(recherche) - 1, -1, -1):
        r = recherche[i]
        reste[i] = reste[i + 1] + poids.get(r, 1.0) * max(o["score"] for o in cands[r])
    best = {"val": None, "cout": None, "choix": None}

    def rec(i, choix, charge, val, cout):
        if best["val"] is not None and val + reste[i] < best["val"]:
            return
        if i == len(recherche):
            if best["val"] is None or val > best["val"] or (val == best["val"] and cout < best["cout"]):
                best.update(val=val, cout=cout, choix=dict(choix))
            return
        r = recherche[i]
        w = poids.get(r, 1.0)
        for o in cands[r]:
            f = o["fournisseur"]
            nc = charge.get(f, 0.0) + w * o["cout"]
            if nc > cmax.get(f, 0.0) + 1e-12:
                continue
            charge[f] = nc
            choix[r] = o
            rec(i + 1, choix, charge, val + w * o["score"], cout + w * o["cout"])
            del choix[r]
            charge[f] = nc - w * o["cout"]

    rec(0, {}, {}, 0.0, 0.0)
    if best["choix"] is not None and complet:
        return etats, {r: best["choix"].get(r) for r in ROLES}, True
    return etats, {r: (min(cands[r], key=lambda o: o["cout"]) if cands[r] else None) for r in ROLES}, False

if __name__ == "__main__":
    import aa as source, budget
    ici = pathlib.Path(__file__).parent
    config = json.loads((ici / "modeles.json").read_text())
    quotas = fusion(json.loads(pathlib.Path(p).read_text()) for p in sys.argv[1:] if not p.startswith("--"))
    maintenant = datetime.now(timezone.utc)
    recalcul = "--recalcul" in sys.argv
    fichier = ici / "etat.json"
    e = json.loads(fichier.read_text()) if fichier.exists() else {}
    e.setdefault("applique", None); e.setdefault("choix", {})
    aa_d = source.donnees()
    abos = list(config["abonnements_actifs"])
    pf, cible = config.get("part_fixe", 0.3), config.get("cible_pct", 95)
    cref = {f: config.get("reference_passee", {}).get(f, 0.0) for f in abos}
    cm = budget.cmax(config, quotas, maintenant, cible)
    etats, choix, faisable = choisir(config, aa_d, quotas, maintenant, cm)
    cout_choix = cout_par_fournisseur(config, choix)
    cout_prec = cout_par_fournisseur(config, e["applique"]) if e["applique"] else cout_choix
    proj = {f: budget.projection(f, quotas.get(f), maintenant, cout_choix.get(f, 0.0), cref[f], pf) for f in abos}
    proj_sans = {f: budget.projection(f, quotas.get(f), maintenant, cout_prec.get(f, 0.0), cref[f], pf) for f in abos}
    fmt = lambda p: "n/a" if p is None else f"{p:.0f} %"
    for f, (texte, _) in etats.items():
        print(f"{f}: {texte}, projection {fmt(proj[f])} avec ces modèles (sans changement {fmt(proj_sans[f])}), "
              f"coût admis {cm[f]:.4f}")
    resume = {}
    for r in ROLES:
        o = choix.get(r)
        if o:
            resume[r] = f"{o['fournisseur']} / {o['modele']} / {o['option']}={o['effort']}"
        else:
            resume[r] = ("inchangé (Claude épuisé : bascule automatique sur le modèle de secours)"
                         if r == "orchestrateur" else "aucun : demander")
        print(f"{r} -> {resume[r]}" + (f" [score {o['score']}]" if o else ""))
    if not faisable:
        print(f"DÉPASSEMENT PRÉVU : aucune combinaison ne tient {cible} %. Choix au moindre coût, à revoir.")
    o = choix.get("orchestrateur")
    print("ORCHESTRATEUR " + (f"claude {o['modele']} {o['effort']}" if o else "inchangé"))
    changes = {r: v for r, v in resume.items() if e["choix"].get(r) != v}
    e["applique"], e["choix"] = choix, resume
    if recalcul:
        print("CHANGEMENT : " + ", ".join(changes) if changes else "INCHANGE")
    fichier.write_text(json.dumps(e, indent=1, ensure_ascii=False))
