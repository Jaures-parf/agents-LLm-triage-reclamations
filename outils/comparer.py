r"""Calibration : compare les décisions de la chaîne à l'index pour les dossiers remis traités.
N'exécutez ce script sur les 20 dossiers de vérification qu'après avoir gelé decision_equipe.
Usage (dans le terminal PowerShell de VS Code, depuis le dossier du projet) : python outils\comparer.py ..\GTA6083_reference\index_dossiers_remis.csv"""
import csv, pathlib, sys
from collections import Counter, defaultdict

RACINE = pathlib.Path(__file__).resolve().parent.parent
LIGNES = RACINE / "sorties" / "lignes"
index = {r["dossier"]: r["decision"] for r in
         csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"), delimiter=";")}

n = ok = 0
matrice = Counter()
par_conf = defaultdict(lambda: [0, 0])
for f in sorted(LIGNES.glob("D*.csv")):
    ligne = next(csv.reader(open(f, encoding="utf-8-sig"), delimiter=";"))
    d, dec, conf = ligne[0], ligne[1], ligne[4]
    if d not in index:  # dossier de contrôle : pas de vérité connue
        continue
    reel = index[d]
    n += 1; ok += dec == reel
    matrice[(reel, dec)] += 1
    par_conf[conf][0] += 1; par_conf[conf][1] += dec == reel
    if dec != reel: print(f"Écart {d} : chaîne {dec}, réel {reel}, confiance {conf}")

print(f"\nAccord : {ok}/{n}")
print("Matrice (lignes = réel, colonnes = chaîne)")
cats = ["GAIN", "REJET", "MIXTE"]
print("        " + " ".join(f"{c:>6}" for c in cats))
for r in cats: print(f"{r:>7} " + " ".join(f"{matrice[(r, c)]:>6}" for c in cats))
print("Accord par niveau de confiance :")
for c in sorted(par_conf): print(f"  confiance {c} : {par_conf[c][1]}/{par_conf[c][0]}")
