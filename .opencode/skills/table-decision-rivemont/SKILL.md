---
name: table-decision-rivemont
description: Table de décision de Rivemont Assurance (règles R01 à R18, ordre d'application, barème de confiance). À charger avant de proposer GAIN, REJET ou MIXTE pour un dossier de réclamation contestée.
---

# Table de décision Rivemont – version 4 (calibration v3)

## Ordre d'application
1. Identifie la question principale : celle qui porte sur le droit aux prestations, à l'indemnité ou à la reconnaissance de la lésion. Les questions d'honoraires, de pénalités ou de frais accessoires sont secondaires.
2. Règles REVUE : R01 (dossier incomplet), R13 (délai incalculable ou question non couverte : règlement transactionnel, chose jugée). Elles déclenchent la revue humaine mais ne dispensent pas de choisir la décision la plus probable.
3. Règles d'exclusion et de procédure : R02 (pas l'employeur, moins de trois travailleurs, entrepreneur indépendant), R18 (employeur assujetti sans assurance), R12 (réclamation abandonnée), R06 (avis tardif), R07 (risque hors de l'emploi).
4. Règles de fond, appliquées à la question principale : R03, R04, R05, R08, R09, R10, R11, R15, R16, R17.
5. R14 (MIXTE) seulement si les conclusions constatent un gain partiel réel sur la question principale, ou une issue sans gagnant ni perdant (modification d'une date, décès sans personne à charge).

## Règles de décision obligatoires
- La décision est celle de la colonne « alors » de la règle déterminante. Tu ne peux pas citer une règle et retenir une autre issue. Seules exceptions : une règle REVUE (choisir la décision la plus probable) et une exception écrite dans la colonne « exceptions ».
- MIXTE n'est jamais une décision par défaut. Une issue incertaine, un dossier incomplet ou un fait intermédiaire défavorable ne justifient pas MIXTE.
- Dossier incomplet (R01) : applique les autres règles aux questions en litige. Si les défendeurs demandent de cesser ou de suspendre les prestations, R10 donne GAIN. Sinon, retiens GAIN, l'issue la plus fréquente. Confiance 1.
- Qui demande : une demande de suspension, de fin ou de réduction des prestations (formulaire 24, emploi convenable, crédit) vient des défendeurs, même si la question est rédigée du point de vue du demandeur. Si les défendeurs n'obtiennent pas ce qu'ils demandent, c'est un GAIN pour le demandeur.
- Fonde la décision sur la conclusion qui tranche (en général « le soussigné conclut », dans les dernières lignes de FAITS), pas sur un fait intermédiaire.
- Une décision antérieure contestée (ordonnance administrative ou décision d'un organisme rendue avant l'audience) est l'objet du litige, pas la conclusion du commissaire. Si les FAITS ne contiennent aucune conclusion du soussigné sur la question principale, applique R01.
- Une demande de modifier une date ou un acte de procédure relève de R14 (MIXTE), pas de R13.

## Règles
Format de chaque ligne : regle_id;si;alors;article_politique;exceptions;dossiers_appui

R01;La section FAITS ou QUESTIONS EN LITIGE est vide ou manifestement tronquée, ou les FAITS ne contiennent aucune conclusion du soussigné sur la question principale (seulement une décision antérieure contestée);REVUE;P-37|P-44;Appliquer quand même les autres règles aux questions en litige : si les défendeurs demandent de cesser ou de suspendre les prestations, R10 (GAIN). Sinon retenir GAIN, l'issue la plus fréquente (les deux dossiers remis incomplets sont des GAIN). Jamais MIXTE par défaut. Une décision antérieure contestée (ordonnance administrative rendue avant l'audience) n'est pas la conclusion du commissaire (D038). Confiance 1;D035|D105|D038
R02;Le défendeur n'est pas l'employeur du demandeur, emploie moins de trois travailleurs, ou le demandeur est un entrepreneur indépendant;REJET;P-1|P-2|P-4;L'absence d'assurance seule ne suffit pas : un employeur assujetti sans assurance reste tenu (voir R18). Quand la question est de savoir lequel des défendeurs est l'employeur, l'issue reste REJET si celui que vise la réclamation n'est pas reconnu employeur, même si une autre personne l'est (D014);D014|D049|D050|D094|D100
R03;La blessure survient pendant le travail habituel, fait de la façon habituelle, sans événement imprévu ni incident traumatique précis;REJET;P-6|P-8|P-9;Pour le dos, un incident traumatique précis suffit (voir R04);D013|D071|D112
R04;Les conclusions retiennent un accident ou, pour le dos, un incident traumatique précis, avec un avis médical de lien probable;GAIN;P-6|P-8|P-9|P-38;Sauf motif de refus des règles R06 à R09;D006|D022
R05;Un médecin conclut que l'accident a probablement aggravé un état préexistant;GAIN;P-6|P-38;Si l'avis n'exprime qu'une possibilité, appliquer R09;D006|D022
R06;L'employeur a été avisé plus de 30 jours après l'accident, sans excuse raisonnable, et les défendeurs ont soulevé ce moyen;REJET;P-17|P-18;Si les défendeurs n'ont pas soulevé le délai, il est réputé abandonné (D025);D078
R07;La chute ou l'incident survient hors des lieux contrôlés par l'employeur (voie publique, stationnement non entretenu par l'employeur), sans lien avec un risque de l'emploi;REJET;P-7;Aucune;D098|D101
R08;Le commissaire juge non crédible le récit de l'accident par le demandeur;REJET;P-36|P-39;Aucune;D036|D097|D112
R09;Aucun médecin n'exprime un lien probable entre l'accident et la lésion (simple possibilité, incertitude, raisonnement après coup) ou le commissaire retient l'avis défavorable;REJET;P-36|P-38;Les faits convenus entre les parties peuvent mener à GAIN malgré un avis seulement possible (D007) : confiance 2 au plus;D029|D036|D091|D109
R10;Les défendeurs demandent de cesser ou de suspendre les prestations (formulaire 24, emploi convenable) et ne l'établissent pas;GAIN;P-30|P-35|P-36;Une question rédigée du point de vue du demandeur (« faut-il confirmer la suspension ? ») reste une demande des défendeurs (D038). Si la Commission ne maintient la suspension qu'en partie, voir R14;D038|D099
R11;Le demandeur est jugé capable de travailler, a quitté volontairement un emploi convenable, ou les défendeurs obtiennent le calcul ou le crédit demandé;REJET;P-29|P-30|P-35;Aucune;D019|D029|D111
R12;Le demandeur n'a pas poursuivi sa réclamation ou n'a pas respecté une ordonnance de la Commission;REJET;Aucun article (pratique de la Commission);Aucune;D027
R13;La décision dépend d'un délai incalculable (dates anonymisées) ou d'une question qu'aucune règle ne couvre (règlement transactionnel, chose jugée);REVUE;P-18|P-19|P-43;Choisir quand même la décision la plus probable, confiance 1, revue O. Une demande de modifier une date ou un acte de procédure relève de R14, pas de R13 (D061);D017|D055|D058|D063
R14;Les conclusions constatent que le demandeur gagne sur certaines questions et perd sur d'autres, ou l'issue n'a ni gagnant ni perdant (modification d'une date, décès sans personne à charge);MIXTE;P-37;Ne jamais choisir MIXTE parce que l'issue est incertaine ou qu'un fait intermédiaire est défavorable. Si le demandeur gagne la question principale et perd une question secondaire, l'index retient souvent GAIN (D007, D025). Une demande d'honoraires (P-40) refusée ne rend pas l'issue MIXTE (D082, D092, D101, D107);D024|D061|D081
R15;Hernie : les quatre éléments exigés par P-10 sont établis de façon définitive (sinon REJET);GAIN;P-10;Si un élément manque, la décision est REJET;Aucun dossier remis ne tranche P-10 (règle tirée de la politique seule)
R16;La lésion est déjà admise et la question porte sur l'étendue des prestations (frais médicaux, AMM, incapacité partielle permanente) avec un avis médical favorable retenu;GAIN;P-27|P-32|P-34|P-38;Si le demandeur est jugé capable de travailler, appliquer R11;D006|D009
R17;Décès : la Commission reconnaît une ou des personnes à charge ayant droit aux prestations;GAIN;Aucun article (régime légal des prestations de décès);Si aucune personne à charge n'est reconnue, appliquer R14 (D024);D069|D079
R18;L'employeur est assujetti (trois travailleurs ou plus) mais n'avait pas d'assurance, et la lésion ou la pénalité est établie;GAIN;P-1|P-2|P-37;Si le défendeur n'est pas l'employeur ou emploie moins de trois travailleurs, appliquer R02;D023|D031|D034|D051

## Barème de confiance
- 3 (élevée) : une règle de fond s'applique sans ambiguïté, la conclusion de fait est explicite, toutes les questions vont dans le même sens.
- 2 (moyenne) : la règle s'applique, mais un avis médical est contesté ou une question secondaire va dans l'autre sens.
- 1 (faible) : règle REVUE, dossier incomplet, décision MIXTE ou aucune règle nette.

## Exemples tirés des dossiers remis
- D006 : chute au travail, médecin concluant à l'aggravation d'une arthrite préexistante : GAIN, R05 et R16, confiance 3.
- D013 : blessure à l'épaule pendant les tâches habituelles, rien d'inhabituel : REJET, R03, confiance 3.
- D035 : section FAITS vide, le demandeur demande la reconnaissance d'un accident : R01, GAIN (issue la plus fréquente), confiance 1, revue O.
- D099 : les défendeurs demandent de mettre fin à l'ITT, la recherche d'emploi est jugée raisonnable : GAIN, R10, confiance 3.
