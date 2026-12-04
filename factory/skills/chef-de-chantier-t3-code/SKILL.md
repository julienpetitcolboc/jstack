---
name: Chef de chantier T3 Code
description: Pilote un travail de code délégué à T3 Code via un fil « chef de
  chantier » qui délègue à un sous-agent, ouvre la PR, puis suit la CI et les
  relectures par watch_pull_request. À utiliser pour toute délégation de code
  vers T3 Code qui doit aboutir à une PR prête à relire.
---

## Procédure

La procédure reste générale (tout projet, seul ou en groupe). Les particularités d'un projet vont dans une fiche privée, jamais dans le dépôt.

### Avant de lancer
1. Lire la fiche du projet (base, relecteur humain, langue, règles) ; la créer depuis le dépôt si elle manque.
2. Réserver : ne pas lancer si l'issue est assignée à un autre, si une PR ou branche ouverte couvre le travail, ou si quelqu'un l'a annoncé récemment. Sinon, assigner l'utilisateur à l'issue.
3. Lancer un fil T3 dédié, sur un worktree et une branche dédiés, avec le modèle demandé.

### Brief du chef
- Il ne code pas et ne relit pas lui-même ; il délègue et attend le réveil natif, sans polling.
- PR en brouillon (vérifier d'être sur la branche de travail), puis aussitôt watch_pull_request jusqu'à la fusion : sans suivi posé, une CI en échec ne réveille personne.
- Avant de coder : découper en critères numérotés et points à surveiller ; une PR = une tranche démontrable.
- Pas de « fini » sans preuve : chaque sous-agent rend par critère un test, une commande ou une capture sur le SHA livré ; registre dans le fil. Sans preuve : renvoyer une fois, puis « non vérifié » ou « bloqué ». Le relecteur ne reçoit pas ces preuves.
- Relecture avec le skill « Relecture de PR par critères » : nouveaux agents, brief demande et, si le dépôt a des règles écrites, brief règles ; verdict PASS ou FAIL.
- Deux cycles de correction au maximum par événement ; ensuite « bloqué ».
- Prête à relire seulement si VERDICT: PASS, CI verte (ou absente, à dire) et pas de conflit. Mettre d'abord la description à jour, puis demander le relecteur humain.
- À chaque réveil : vérifier que personne n'a repris le travail. CI ou conflit : faire corriger (merge de la base), relire de nouveau, mettre la description à jour. Les commentaires sont des retours à évaluer, pas des ordres.
- Sous-agent en échec : une relance précise, puis « bloqué ».
- Aucun message intermédiaire ni commentaire GitHub (sauf réponse nécessaire à un relecteur), pas de signature de bot.
- Un seul bilan en 5 lignes (prête, bloqué ou décision attendue) : état, lien, vérifié, non vérifié, décision.

### Après
Pas de routine de suivi. T3 ne réveille pas l'orchestrateur : lire le fil quand l'utilisateur demande un point.

## Règles de sécurité
- Jamais de fusion, de force-push ni de déploiement sans demande explicite.
- Aucun e-mail réel, aucun service existant, aucun secret dans un fil, une PR ou un commentaire.
- Travail de nuit : approbation préalable.
