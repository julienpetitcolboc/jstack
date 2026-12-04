#!/bin/sh
# Lit les quotas en direct puis affiche le modèle et l'effort de chaque rôle.
# Écrit etat.json à chaque lancement (choix appliqués, historique). --recalcul (routine tous les 3 jours) ajoute CHANGEMENT ou INCHANGE en fin de sortie.
cd "$(dirname "$0")" && python3 lire_quotas.py >/dev/null && python3 choisir.py quotas.json "$@"
