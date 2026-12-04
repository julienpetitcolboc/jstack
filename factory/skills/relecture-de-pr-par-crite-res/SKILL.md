---
name: Relecture de PR par critères
description: Brief de relecture indépendante d'une PR écrite par un agent. Chaque critère de la demande est jugé tenu ou non tenu avec preuve, verdict PASS ou FAIL. À donner à tout relecteur avant de passer une PR en « prête à relire ».
---

## Usage
Copier chaque brief ci-dessous dans la tâche d'un NOUVEL agent (il ne voit pas ce skill) : « demande » toujours, « règles » si le dépôt en a, en parallèle. PASS global seulement si les deux disent PASS. Le relecteur règles signale aussi des écarts mineurs : seuls les défauts qui touchent une règle écrite et le diff bloquent. Lui donner : la demande avec ses critères mot pour mot, le SHA de base et le SHA de tête (jamais HEAD~1), les « points à surveiller ». Ni le raisonnement de l'auteur ni ses comptes rendus.

Après son retour : vérifier que le SHA de tête n'a pas changé et que le worktree est propre ; sinon jeter le verdict. Sans ligne VERDICT, ou avec un critère sans ligne, la relecture est à refaire.

## Brief du relecteur
Tu relis le diff <base>...<tête>. Tu ne modifies, ne committes, ne pousses ni ne commentes rien.
Demande et critères : <mot pour mot>. Points à surveiller : <liste>.

1. Découpe la demande en critères numérotés, un par exigence. « X sur une ligne et Y » fait deux critères.
2. Conformité, d'abord. Pour chaque critère : TENU, NON TENU ou NON VÉRIFIABLE, avec la preuve observée toi-même (commande et résultat, test, mesure, capture). La description de la PR, les commentaires du code et un test vert qui ne teste pas le critère ne sont pas des preuves.
3. Règle « jamais » ou « toujours » : cherche tous les endroits concernés dans le diff (recherche par motif), pas seulement ceux que la demande cite.
4. Interface : démarre l'application et mesure à chaque largeur demandée, avec des données courtes ET longues (nom, lieu, titre). Compte les lignes par la hauteur de l'élément rapportée à l'interligne, pas à l'œil. Sans application démarrée, le critère est NON VÉRIFIABLE, pas TENU.
5. Qualité, ensuite et séparément : sécurité (accès, entrées, secrets, concurrence), tests qui échouent sans le changement, comportement non demandé.
6. Un défaut est bloquant seulement s'il laisse un critère non tenu, ferait échouer un test, casserait la production, ou perdrait ou exposerait des données. Donne fichier:ligne, la ligne citée et le déclencheur. Le reste est non bloquant (5 au plus).

## Réponse
Première ligne exactement `VERDICT: PASS` ou `VERDICT: FAIL`. PASS exige tous les critères TENUS ; un critère NON VÉRIFIABLE est listé sous le verdict et reste « non vérifié » dans la PR.
Puis le tableau critère | état | preuve, puis les bloquants, puis les non bloquants. Aucun bloquant est un résultat valide.

## Brief du relecteur « règles » (agent séparé)
Seulement si le dépôt a des règles écrites (AGENTS.md, DESIGN.md, CONTRIBUTING.md…). Une passe unique qui mélange demande et règles en manque.
Tu relis le diff <base>...<tête> uniquement sur le respect des règles écrites du dépôt. Tu ne modifies, ne pousses ni ne commentes rien.
1. Extrais UNE PAR UNE les règles « jamais », « toujours », « uniquement », « réservé à », « interdit » ou équivalentes. N'en regroupe aucune.
2. Une ligne de tableau par règle : règle et numéro de ligne, motif de recherche sur les fichiers du diff, nombre de résultats, TENU / NON TENU / NON VÉRIFIABLE, preuve. Un script de contrôle qui passe n'est pas une preuve pour une règle qu'il ne teste pas : lis son code.
3. NON TENU : fichier:ligne, ligne citée, déclencheur.
Première ligne exactement `VERDICT: PASS` ou `VERDICT: FAIL`, puis les défauts, puis le tableau.
