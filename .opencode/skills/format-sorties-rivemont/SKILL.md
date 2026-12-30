---
name: format-sorties-rivemont
description: Formats de sortie de la chaîne Rivemont (ligne CSV des décisions, contrôles de validité, règles de renvoi en revue humaine, gabarit de trace). À charger avant d'écrire dans sorties/lignes ou sorties/traces.
---

# Sorties de la chaîne Rivemont

## Ligne CSV (sorties/lignes/Dxxx.csv)
Une seule ligne, sans en-tête, séparateur point-virgule, UTF-8 :
dossier;decision;regles_appliquees;justification;confiance;revue_humaine
Exemple : D006;GAIN;R04|R05;Chute documentée en aidant un patient. Le chirurgien conclut que la lésion a aggravé l'arthrite préexistante et rendu nécessaire le remplacement du genou.;3;N

## Contrôles obligatoires avant écriture
1. decision vaut GAIN, REJET ou MIXTE (jamais REVUE).
2. regles_appliquees : au moins une règle, format Rnn, séparées par |.
3. justification : 50 mots au plus, aucun point-virgule, aucun saut de ligne, uniquement des faits présents dans la fiche de l'analyste.
4. confiance vaut 1, 2 ou 3 ; revue_humaine vaut O ou N.

## Renvoi en revue humaine : revue_humaine = O si au moins un cas
- confiance = 1 ;
- dossier incomplet selon l'analyste ;
- décision MIXTE ;
- désaccord entre l'issue pressentie par l'analyste et la décision ;
- un contrôle a échoué deux fois ;
- REJET fondé sur une contestation de causalité médicale ou de crédibilité (P-45 exige alors un second gestionnaire).

## Trace (sorties/traces/Dxxx.md)
# Trace Dxxx
- Date et heure, modèle(s), version de la table
## Fiche de l'analyste (JSON complet)
## Proposition du décideur (JSON complet)
## Contrôles (un par ligne : réussi ou échoué, avec motif)
## Renvoi en revue (O ou N, avec le cas déclencheur)
## Ligne CSV écrites