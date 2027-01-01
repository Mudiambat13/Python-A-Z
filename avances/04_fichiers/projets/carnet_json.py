"""Carnet de contacts sauvegardé en JSON."""
import json
from pathlib import Path

FICHIER = Path(__file__).parent / "sorties" / "contacts.json"


def charger(chemin=FICHIER):
    if not chemin.exists():
        return {}
    return json.loads(chemin.read_text(encoding="utf-8"))


def enregistrer(contacts, chemin=FICHIER):
    chemin.parent.mkdir(exist_ok=True)
    chemin.write_text(json.dumps(contacts, ensure_ascii=False, indent=2),
                      encoding="utf-8")


if __name__ == "__main__":
    contacts = charger()
    contacts[input("Nom : ")] = input("Téléphone : ")
    enregistrer(contacts)
    print(contacts)
