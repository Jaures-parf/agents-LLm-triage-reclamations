# Corrections après la vérification manuelle (phase 13, étape 5)

Chaîne d'origine : v3 (table v4), celle qui a produit les 40 décisions de contrôle et les 20 décisions de vérification. Ces fichiers ne sont PAS modifiés.
Chaîne corrigée : v4 (table v5), testée seulement sur les 5 dossiers en écart. Mesure non indépendante : les corrections ont été conçues à partir de ces mêmes 5 dossiers.

## Corrections apportées (générales, une par cause)

1. Cas REVUE ou dossier incomplet : la décision suit la conclusion du dossier quand elle existe ; une fin de non-recevoir des défendeurs (chose jugée, défaut de poursuivre) sans conclusion contraire donne REJET ; le décideur ne doit plus déclarer « sans conclusion » un dossier dont la fiche cite une conclusion. Vise D055 et D058.
2. Perte partielle explicite (une chirurgie jugée non liée, un changement de médecin refusé) : MIXTE même si le point est secondaire, sauf honoraires et réclamation pour une autre partie du corps. L'analyste doit créer une question défavorable pour ce point, et ne plus attribuer de sens sans conclusion explicite. Vise D065 et D114.
3. Orchestrateur : un désaccord avec l'issue pressentie par l'analyste déclenche la revue humaine mais ne force plus le décideur à s'aligner. Vise D033.

## Résultats (relance du 3 décembre 2026)

| Dossier | Réel | Chaîne v3 | Chaîne v4 corrigée | Écart corrigé ? |
| --- | --- | --- | --- | --- |
| D033 | GAIN | MIXTE | MIXTE | Non |
| D055 | REJET | GAIN | REJET | Oui |
| D058 | REJET | GAIN | REJET | Oui |
| D065 | MIXTE | GAIN | GAIN | Non |
| D114 | MIXTE | GAIN | MIXTE | Oui |

Bilan : **3 écarts sur 5 disparaissent** après correction (D055, D058, D114).

Écarts qui persistent :
- D033 (MIXTE au lieu de GAIN) : la chaîne voit toujours un gain partiel (AMM non atteinte, mais capacité de travail moyenne). La frontière entre GAIN et MIXTE reste floue quand le demandeur obtient l'essentiel sans tout obtenir.
- D065 (GAIN au lieu de MIXTE) : sans conclusion explicite sur le changement de médecin, la chaîne ne peut pas savoir que cette demande a été refusée ; seule la décision finale, absente des FAITS, l'indique. Limite des données plutôt que de la table.

Limites : mesure non indépendante (corrections conçues sur ces 5 dossiers) ; les 40 décisions de contrôle n'ont pas été relancées avec la v4, on ignore donc si la correction 2 (MIXTE pour une perte partielle) aurait transformé des GAIN justes en MIXTE. Les décisions remises restent celles de la v3.
