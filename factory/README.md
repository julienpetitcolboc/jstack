# Factory : choix des modèles et méthode de chantier

Contenu :
- `modeles/` : choix déterministe du modèle et de l'effort par rôle (code, relecture, planification, chef de chantier, orchestrateur), sous contrainte de quota.
  - `lire_quotas.py` lit les quotas (commande `claude -p /usage` et API OpenCode Go). Variables : `CLAUDE_BIN` si `claude` n'est pas dans le PATH, `OPENCODE_GO_KEY_FILE` (fichier de clé OpenCode Go).
  - `aa.py` lit les scores et coûts par tâche d'Artificial Analysis (variable `ARTIFICIAL_ANALYSIS_KEY_FILE`, fichier de clé API). Cache de 24 h.
  - `budget.py` projette la consommation à la remise à zéro et calcule le coût admis.
  - `choisir.py` choisit modèle et effort par rôle (frontière de Pareto, recherche exacte sous plafond).
  - `lancer.sh` enchaîne lecture des quotas et choix. `./lancer.sh --recalcul` pour le recalcul périodique.
  - `modeles.json` : abonnements, prix, poids des rôles, plafond. Valeurs d'exemple à recalibrer ; `reference_passee` doit rester > 0, sinon le coût d'un choix n'influence plus la projection.
  - Tests : `cd modeles && python3 test_choisir.py`.
- `chef-de-chantier.md` : méthode du fil « chef de chantier » pour un travail de code via T3 Code.
- `relecture.md` : méthode de relecture.
- `skills/` : les deux skills correspondants.
