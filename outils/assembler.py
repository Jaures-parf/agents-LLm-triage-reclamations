r"""Assemble sorties/lignes/*.csv en decisions_controle.csv et valide chaque ligne.
Usage (dans le terminal PowerShell de VS Code, depuis le dossier du projet) : python outils\assembler.py"""
import csv, pathlib, re, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
GABARIT = RACINE / "gabarits" / "decisions_controle.csv"
TABLE = RACINE / "sorties" / "table_decision.csv"
LIGNES = RACINE / "sorties" / "lignes"
SORTIE = RACINE / "sorties" / "decisions_controle.csv"

def lire(chemin):
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter=";"))

regles = {r[0] for r in lire(TABLE)[1:] if r}
gabarit = lire(GABARIT)
entete, dossiers = gabarit[0], [r[0] for r in gabarit[1:] if r]
erreurs, lignes_ok = [], []

for d in dossiers:
    f = LIGNES / f"{d}.csv"
    if not f.exists():
        erreurs.append(f"{d} : ligne absente")
        lignes_ok.append([d, "", "", "", "", ""])
        continue
    lignes = [l for l in lire(f) if l]
    if len(lignes) != 1 or len(lignes[0]) != 6:
        erreurs.append(f"{d} : il faut exactement une ligne de 6 colonnes")
        lignes_ok.append([d, "", "", "", "", ""])
        continue
    dos, dec, reg, just, conf, rev = [c.strip() for c in lignes[0]]
    if dos != d: erreurs.append(f"{d} : identifiant {dos} différent")
    if dec not in {"GAIN", "REJET", "MIXTE"}: erreurs.append(f"{d} : decision {dec!r} invalide")
    liste = reg.split("|") if reg else []
    if not liste or any(not re.fullmatch(r"R\d{2}", r) for r in liste):
        erreurs.append(f"{d} : regles_appliquees {reg!r} mal formées")
    inconnues = [r for r in liste if r not in regles]
    if inconnues: erreurs.append(f"{d} : règles absentes de la table {inconnues}")
    if len(just.split()) > 50: erreurs.append(f"{d} : justification de {len(just.split())} mots")
    if conf not in {"1", "2", "3"}: erreurs.append(f"{d} : confiance {conf!r} invalide")
    if rev not in {"O", "N"}: erreurs.append(f"{d} : revue_humaine {rev!r} invalide")
    lignes_ok.append([d, dec, reg, just, conf, rev])

with open(SORTIE, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";", lineterminator="\r\n")
    w.writerow(entete)
    w.writerows(lignes_ok)

print(f"{len(dossiers)} dossiers, {len(erreurs)} erreur(s) -> {SORTIE}")
for e in erreurs: print("  -", e)
sys.exit(1 if erreurs else 0)
