# LLM agent pipeline for claims triage

[Version française](README.md)

**Three agents read a disputed claim, apply a decision table and propose a justified outcome, or hand over to a human. On 20 manually checked files, the pipeline matches 15 actual decisions; our own team, which had read the same files, matched 13.**

## The problem

An insurer wants to triage its disputed workers' compensation claims: granted, denied or mixed. A plausible answer is not enough. It must be justified, traceable and open to review. *Rivemont Assurance is a fictional company.*

## Architecture

```mermaid
flowchart LR
  D[Claim file] --> O[Orchestrator<br/>checks, only one allowed to write]
  O <--> A[Analyst<br/>extracts facts, does not decide]
  O <--> C[Decider<br/>applies the decision table]
  O --> S[Decision and trace]
  O --> H[Human review]
```

- **Reading and deciding are separate.** The analyst does not know the rules, so it cannot bend the facts to fit a decision.
- **The rules live in a skill**, not in the agents, and can be fixed without touching anything else.
- **Least privilege.** No shell commands, no internet access, writes restricted to `sorties/`.
- **Every decision leaves a trace**: fact sheet, rules cited, checks, confidence.

![The orchestrator calls the analyst, then the decider](captures/E6a.png)

## Results

| Measure | Result |
|---|---|
| Calibration, 15 files (v1, v2, v3) | 8, 11, then 14 correct |
| Test, 5 files never used before | 3 correct |
| Verification, 20 files | 15 correct (human team: 13) |
| High confidence (3 out of 3) | 13 correct out of 13 |
| Low confidence (1 out of 3) | 14 correct out of 21 |
| Control files sent to a human | 19 out of 40 |

**The most useful result is the confidence level:** the pipeline knows fairly well when it does not know. We therefore recommend it for triage, not for deciding alone.

## What we learned

- **Permissions must be tested.** Despite being denied access, the orchestrator managed to read the file containing the real answers. We closed the session, added a second barrier and ran the test again.
- **Calibration overfits.** The gap between 14 out of 15 and 3 out of 5 shows it. Our fixes pushed the pipeline towards "granted": 6 of its 7 errors outside calibration go that way.
- **The fastest model is not always the right one.** ERNIE 5.5 Flash Preview was twice as fast as Nemotron 3.5 Super VL with the same score, but it took actions nobody had asked for.

## Limitations

- Few files measured: on the test set, each file is worth 20 points.
- Some of the 20 verified files helped build the table, so 15 out of 20 may be slightly optimistic.
- The files include the commissioner's findings, which would not exist during real triage.
- Free models are acceptable for anonymized public decisions, not for real medical files.

## Run it

Check and assemble the 40 decisions provided (Python only, no model needed):

```bash
python outils/assembler.py
```

Note: this command rewrites `sorties/decisions_controle.csv` from the raw rows. The published file includes two edits made during review (D001 sent to human review, D073's justification translated).

Process a file with the agents:

```powershell
npm install -g opencode-ai@1
opencode auth login
opencode run --agent rivemont-orchestrateur "Traite le dossier D001"
```

opencode stores the OpenRouter key outside the repository. Claim files go in `donnees/dossiers_controle/`; they are not included.

## Contents

| Item | Purpose |
|---|---|
| `.opencode/agents/`, `.opencode/skills/` | The 3 agents and 2 skills (version 3, in French) |
| `sorties/table_decision.csv` | The 18 rules |
| `sorties/decisions_controle.csv`, `sorties/lignes/` | The 40 decisions |
| `sorties/traces/` | Three sample traces |
| `outils/` | Batch runs, validation, agreement measurement |
| `docs/` | Calibration log and corrections |
| `rapport/rapport.pdf` | Full report (in French) |

## Context

Team project (two people), Rivemont Challenge, AI in Management course GTA6083, Université du Québec en Outaouais, fall 2026. I contributed to every stage: each team member worked across the whole project so that everyone would master the full workflow.

**Use of AI.** Claude (Anthropic) helped write the first versions of the agents, skills, table and scripts, as well as the report. The team tested, measured and corrected the pipeline. Details are in appendix A of the report.

**Data.** Files adapted from Manathunga and Doan (2025), *Workers_Comp_Decisions*, Mendeley Data, [doi:10.17632/b6n2vn2d69.1](https://doi.org/10.17632/b6n2vn2d69.1), CC BY 4.0 licence.

**Skills:** LLM agents, prompt engineering, model evaluation, guardrails and permissions, human oversight, Python, PowerShell.
