# Chaîne d'agents LLM pour le tri de réclamations

[English version](README.en.md)

**Trois agents lisent un dossier contesté, appliquent une table de décision et proposent une issue justifiée, ou passent la main à un humain. Sur 20 dossiers vérifiés à la main, la chaîne retrouve 15 décisions réelles ; notre équipe, qui avait lu les mêmes dossiers, 13.**

## Le problème

Un assureur veut trier ses réclamations d'accidents du travail contestées : gain, rejet ou issue mixte. Une réponse plausible ne suffit pas. Il faut pouvoir la justifier, la retracer et la reprendre. *Rivemont Assurance est une entreprise fictive.*

## L'architecture

```mermaid
flowchart LR
  D[Dossier] --> O[Orchestrateur<br/>contrôle, seul à écrire]
  O <--> A[Analyste<br/>extrait les faits, ne décide pas]
  O <--> C[Décideur<br/>applique la table de décision]
  O --> S[Décision et trace]
  O --> H[Revue humaine]
```

- **Lire et décider sont séparés.** L'analyste ne connaît pas les règles, ce qui l'empêche de plier les faits à une décision.
- **Les règles vivent dans un skill**, pas dans les agents : on les corrige sans toucher au reste.
- **Le moindre privilège.** Aucune commande, aucun accès Internet, écriture limitée à `sorties/`.
- **Chaque décision laisse une trace** : fiche de faits, règles citées, contrôles, confiance.

![L'orchestrateur appelle l'analyste puis le décideur](captures/E6a.png)

## Les résultats

| Mesure | Résultat |
|---|---|
| Calibration, 15 dossiers (v1, v2, v3) | 8, 11, puis 14 justes |
| Test, 5 dossiers jamais utilisés | 3 justes |
| Vérification, 20 dossiers | 15 justes (équipe humaine : 13) |
| Confiance élevée (3 sur 3) | 13 justes sur 13 |
| Confiance faible (1 sur 3) | 14 justes sur 21 |
| Dossiers de contrôle envoyés à un humain | 19 sur 40 |

**Le résultat le plus utile est le niveau de confiance :** la chaîne sait assez bien quand elle ne sait pas. Nous recommandons donc de l'utiliser pour trier, pas pour décider seule.

## Ce que le projet nous a appris

- **Une permission se teste.** Malgré l'interdiction, l'orchestrateur a réussi à lire le fichier des vraies réponses. Nous avons fermé la session, ajouté une seconde barrière et refait le test.
- **La calibration surajuste.** L'écart entre 14 sur 15 et 3 sur 5 le montre. Nos corrections ont poussé la chaîne vers « gain » : 6 de ses 7 erreurs hors calibration vont dans ce sens.
- **Le modèle le plus rapide n'est pas toujours le bon.** ERNIE 5.5 Flash Preview répondait deux fois plus vite que Nemotron 3.5 Super VL, à note égale, mais lançait des actions non demandées.

## Les limites

- Peu de dossiers mesurés : sur le test, chaque dossier pèse 20 points.
- Certains des 20 dossiers vérifiés ont servi à construire la table : 15 sur 20 est peut-être un peu optimiste.
- Les dossiers contiennent les conclusions du commissaire, absentes lors d'un tri réel.
- Des modèles gratuits conviennent à des décisions publiques anonymisées, pas à de vrais dossiers médicaux.

## Lancer le projet

Vérifier et assembler les 40 décisions fournies (Python seul, sans modèle) :

```bash
python outils/assembler.py
```

Attention : cette commande réécrit `sorties/decisions_controle.csv` à partir des lignes brutes. Le fichier publié contient deux retouches faites à la relecture (renvoi en revue de D001, justification de D073 traduite).

Traiter un dossier avec les agents :

```powershell
npm install -g opencode-ai@1
opencode auth login
opencode run --agent rivemont-orchestrateur "Traite le dossier D001"
```

La clé OpenRouter est enregistrée par opencode, hors du dépôt. Les dossiers vont dans `donnees/dossiers_controle/` ; ils ne sont pas inclus.

## Contenu

| Élément | Rôle |
|---|---|
| `.opencode/agents/`, `.opencode/skills/` | Les 3 agents et les 2 skills (version 3) |
| `sorties/table_decision.csv` | Les 18 règles |
| `sorties/decisions_controle.csv`, `sorties/lignes/` | Les 40 décisions |
| `sorties/traces/` | Trois traces d'exemple |
| `outils/` | Lancement en lot, validation, mesure de l'accord |
| `docs/` | Journal de calibration et corrections |
| `rapport/rapport.pdf` | Rapport complet |

## Contexte

Projet réalisé en équipe de deux, Défi Rivemont, cours GTA6083 (Applications de l'intelligence artificielle en gestion), Université du Québec en Outaouais, automne 2026. J'ai participé à toutes les étapes : dans l'équipe, chacun a travaillé sur l'ensemble du projet pour en maîtriser toute la chaîne.

**Usage de l'IA.** Claude (Anthropic) a aidé à écrire les premières versions des agents, des skills, de la table et des scripts, ainsi que le rapport. L'équipe a testé, mesuré et corrigé la chaîne. Le détail figure à l'annexe A du rapport.

**Données.** Dossiers adaptés de Manathunga et Doan (2025), *Workers_Comp_Decisions*, Mendeley Data, [doi:10.17632/b6n2vn2d69.1](https://doi.org/10.17632/b6n2vn2d69.1), licence CC BY 4.0.

**Compétences :** agents LLM, ingénierie de prompts, évaluation de modèles, garde-fous et permissions, supervision humaine, Python, PowerShell.
