import csv
import json
from pathlib import Path

dossier = Path(__file__).parent / "sorties"
dossier.mkdir(exist_ok=True)

# Texte
texte = dossier / "notes.txt"
texte.write_text("ligne 1\n", encoding="utf-8")
with texte.open("a", encoding="utf-8") as f:     # "a" : ajouter
    f.write("ligne 2\n")
with texte.open(encoding="utf-8") as f:
    for ligne in f:
        print(ligne.rstrip())

# CSV
with (dossier / "eleves.csv").open("w", newline="", encoding="utf-8") as f:
    ecrivain = csv.DictWriter(f, fieldnames=["nom", "note"])
    ecrivain.writeheader()
    ecrivain.writerow({"nom": "Ana", "note": 15})
with (dossier / "eleves.csv").open(newline="", encoding="utf-8") as f:
    print(list(csv.DictReader(f)))

# JSON
donnees = {"ville": "Kolwezi", "langages": ["Python"]}
(dossier / "config.json").write_text(
    json.dumps(donnees, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.loads((dossier / "config.json").read_text(encoding="utf-8")))
