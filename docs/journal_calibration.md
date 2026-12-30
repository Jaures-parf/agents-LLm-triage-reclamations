# Journal de calibration – chaîne Rivemont

## Version 1 (table v2, 27 novembre 2026)

Résultat sur les 15 dossiers de calibration : **8/15**.
Matrice : GAIN réel jamais trouvé (2 REJET, 3 MIXTE) ; 1 REJET réel classé MIXTE ; 1 MIXTE réel classé GAIN.
Confiance : 1/7 juste à confiance 1, 2/2 à confiance 2, 5/6 à confiance 3.
Revue humaine : les 7 erreurs ont toutes été renvoyées en revue (O), y compris D007 (REJET fondé sur R09, renvoi exigé par P-45).

| Dossier | Chaîne → réel | Cause observée dans la trace | Type d'erreur |
| --- | --- | --- | --- |
| D007 | REJET (3) → GAIN | L'analyste retient l'avis « pourrait avoir causé » (lignes 27-28) ; R09 appliquée. Les faits sont convenus entre les parties et l'index retient GAIN. | Limite de la table (cas difficile) |
| D014 | MIXTE (1) → REJET | Le décideur combine R02 et R14 parce qu'une autre personne est reconnue employeur ; l'exception de R02 l'y a conduit. | Règle mal formulée (R02) |
| D017 | REJET (1) → GAIN | Règlement transactionnel : R13 (REVUE). L'analyste a aussi signalé à tort un dossier « tronqué ». | Cas REVUE, erreur attendue |
| D035 | MIXTE (1) → GAIN | FAITS vide : le décideur choisit MIXTE parce que « l'issue est indéterminée ». | MIXTE utilisé par défaut |
| D038 | MIXTE (1) → GAIN | L'analyste cite un fait intermédiaire (« l'employeur aurait eu un poste », ligne 21) au lieu de la conclusion, et attribue la demande de suspension au demandeur. Le décideur cite R11, R16 et R14 à la fois. | Lecture de la fiche + règles contradictoires |
| D061 | GAIN (1) → MIXTE | Le décideur cite R14 (issue MIXTE) mais retient GAIN. | Décision incohérente avec la règle citée |
| D105 | MIXTE (1) → GAIN | FAITS vide ; les défendeurs demandaient de cesser les prestations (R10) ; MIXTE choisi par défaut. Fiche de l'analyste hors format (clés inventées). | MIXTE par défaut + format de fiche |

## Corrections de la version 2 (table v3)

1. **Décideur et skill** : la décision doit être l'issue de la règle déterminante ; MIXTE seulement si R14 s'applique vraiment, jamais par défaut ; dossier incomplet → R10 si les défendeurs demandent de cesser, sinon GAIN (issue la plus fréquente). Corrige D035, D061, D105, et en partie D014 et D038.
2. **Analyste** : schéma JSON strict (mêmes clés pour tous les dossiers) ; une demande de suspension ou de fin des prestations vient des défendeurs ; citer la conclusion qui tranche plutôt qu'un fait intermédiaire ; nouveau champ « principale » ; issue_pressentie sans GAIN/REJET/MIXTE. Corrige D038 et D105.
3. **Orchestrateur** : contrôle du format de la fiche ; contrôle de cohérence entre la décision et l'issue des règles citées (lecture de sorties/table_decision.csv) ; version de la table inscrite dans la trace. Aurait intercepté D038 et D061.
4. **Table** : R01 (décision par défaut GAIN), R02 (cas de plusieurs défendeurs, D014), R10 (demande rédigée du point de vue du demandeur, D038), R13 (choisir la décision la plus probable), R14 (jamais MIXTE par défaut), R09 (faits convenus : confiance 2 au plus, D007).

Volontairement non corrigé : D017 (cas REVUE, les règlements transactionnels donnent deux GAIN et deux REJET dans les dossiers remis : aucune règle fiable) ; D007 n'est pas transformé en GAIN par une règle ad hoc, seule la confiance est plafonnée.

## Version 2 (table v3, 28 novembre 2026)

Résultat : **11/15**. Matrice : GAIN réel trouvé 2 fois sur 5 (3 REJET) ; REJET réel trouvé 8 fois sur 8 ; MIXTE réel trouvé 1 fois sur 2 (1 GAIN).
Confiance : 3/6 juste à confiance 1, 3/4 à confiance 2, 5/5 à confiance 3. Plus aucun MIXTE choisi par défaut : D014, D035 et D105 sont corrigés.

| Dossier | Chaîne → réel | Cause observée dans la trace | Suite |
| --- | --- | --- | --- |
| D007 | REJET (2) → GAIN | Même cas qu'en v1 ; la confiance est passée de 3 à 2 comme prévu | Accepté (cas difficile, renvoyé en revue) |
| D017 | REJET (1) → GAIN | Règlement transactionnel, R13 | Accepté (cas REVUE) |
| D038 | REJET (1) → GAIN | L'analyste attribue maintenant bien la demande de suspension aux défendeurs, mais cite comme conclusion la décision administrative antérieure contestée (ligne 23). Les FAITS s'arrêtent sans conclusion du soussigné sur la suspension (l'analyste le note). Faux échec de contrôle : regles_appliquees reçu en liste JSON, ce qui a abaissé la confiance à 1. | Corrigé en v3 |
| D061 | GAIN (1) → MIXTE | Le décideur applique R13 (« procédure ») au lieu de R14 (« modification d'une date ») : les deux règles se chevauchaient. La fiche de l'analyste n'avait pas le bon format (questions en texte, elements_P37 en liste) et le contrôle de l'orchestrateur ne l'a pas arrêtée. | Corrigé en v3 |

## Corrections de la version 3 (table v4) – dernière version de calibration

1. **Table** : R13 ne couvre plus la « procédure » ; une demande de modifier une date ou un acte de procédure relève de R14 (chevauchement supprimé). R01 couvre aussi les FAITS sans conclusion du soussigné sur la question principale ; une décision antérieure contestée n'est pas la conclusion du commissaire.
2. **Analyste** : ne jamais citer une décision antérieure contestée comme conclusion ; format précisé (questions = liste d'objets, elements_P37 = objet).
3. **Orchestrateur** : contrôle de format détaillé ; la conversion de regles_appliquees (liste JSON → R01|R02) n'est plus traitée comme une erreur.

Ces corrections sont générales (chevauchement de deux règles, confusion entre décision contestée et conclusion, format) et non propres à un dossier. Nous arrêtons la calibration après la v3 pour ne pas ajuster la chaîne aux 15 dossiers, quel que soit le résultat.

## Version 3 (table v4, 2 décembre 2026)

Résultat : **14/15**. Matrice : GAIN réel trouvé 4 fois sur 5 (1 REJET) ; REJET réel trouvé 8 fois sur 8 ; MIXTE réel trouvé 2 fois sur 2.
Confiance : 8/9 juste à confiance 1, 2/2 à confiance 2, 4/4 à confiance 3.
Renvois en revue : au moins les 9 dossiers à confiance 1, que la règle de renvoi envoie toujours à un humain.

| Dossier | Chaîne → réel | Commentaire |
| --- | --- | --- |
| D017 | REJET (1) → GAIN | Règlement transactionnel (R13, REVUE) : erreur attendue, renvoyée en revue humaine. Non corrigé volontairement. |

D038 et D061 sont corrigés par les changements généraux de la v3. D007 devient juste sans règle propre à ce dossier.

Réserves : 14/15 est probablement optimiste, car ces 15 dossiers ont servi à corriger la chaîne ; la mesure réaliste est celle du jeu de test. La chaîne est prudente : 9 dossiers sur 15 sont à confiance 1 et partent en revue humaine, ce qui limite le gain de temps pour Rivemont. Les décisions à confiance 2 ou 3 sont justes à 6 sur 6.

Fin de la calibration : aucune correction après cette version.

## Test final (5 dossiers jamais utilisés : D003, D041, D057, D085, D119), 2 décembre 2026

Résultat : **3/5** avec la v3, sans aucune correction ensuite.
Matrice : GAIN réel trouvé 3 fois sur 3 ; REJET réel trouvé 0 fois sur 2 (2 GAIN).
Confiance : 2/4 juste à confiance 1, 1/1 à confiance 2.

| Dossier | Chaîne → réel | Commentaire |
| --- | --- | --- |
| D041 | GAIN (1) → REJET | Renvoyé en revue humaine (confiance 1) |
| D119 | GAIN (1) → REJET | Renvoyé en revue humaine (confiance 1) |

Interprétation : l'écart entre 14/15 en calibration et 3/5 en test indique un ajustement partiel aux 15 dossiers. Les deux erreurs sont l'inverse du défaut de la v1 (REJET classés GAIN) : les corrections « jamais MIXTE par défaut » et « GAIN pour un dossier incomplet » ont probablement fait pencher la chaîne vers GAIN. Cinq dossiers donnent une estimation très imprécise (un dossier = 20 points). Les deux erreurs étaient à confiance 1 et seraient passées par un humain.

Sur l'ensemble v3 + test (20 dossiers) : 17/20 ; à confiance 2 ou 3, 7/7.
