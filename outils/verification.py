r"""Remplit verification_manuelle.csv : decision_systeme (chaîne), decision_reelle (index), accord.
Garde decision_equipe et cause_ecart déjà saisies. Lancer SEULEMENT après le gel de decision_equipe.
Usage (dans le terminal PowerShell de VS Code, depuis le dossier du projet) : python outils\verification.py ..\GTA6083_reference\index_dossiers_remis.csv"""
import csv, pathlib, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
FICHIER = RACINE / "sorties" / "verification_manuelle.csv"
LIGNES = RACINE / "sorties" / "lignes"
index = {r["dossier"]: r["decision"] for r in
         csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"), delimiter=";")}

with open(FICHIER, encoding="utf-8-sig", newline="") as f:
    lignes = list(csv.reader(f, delimiter=";"))
entete, corps = lignes[0], [l for l in lignes[1:] if l]
for l in corps:
    d = l[0]
    f = LIGNES / f"{d}.csv"
    systeme = next(csv.reader(open(f, encoding="utf-8-sig"), delimiter=";"))[1] if f.exists() else ""
    l[2], l[3] = systeme, index.get(d, "")
    l[4] = "O" if systeme and systeme == l[3] else "N"
    if l[4] == "O": l[5] = ""
    if not l[1]: print(f"Attention : {d} sans decision_equipe")
    if l[4] == "N" and not l[5]: print(f"À rédiger : cause_ecart de {d} ({systeme} contre {l[3]})")

with open(FICHIER, "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f, delimiter=";", lineterminator="\r\n").writerows([entete] + corps)

eq = sum(l[1] == l[3] for l in corps); sy = sum(l[4] == "O" for l in corps)
print(f"Accord système/réel : {sy}/{len(corps)} ; accord équipe/réel : {eq}/{len(corps)}")
