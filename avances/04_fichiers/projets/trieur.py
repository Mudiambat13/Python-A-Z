"""Ranger les fichiers d'un dossier par extension (simulation par défaut)."""
import sys
from pathlib import Path


def planifier(dossier):
    plan = []
    for fichier in sorted(Path(dossier).iterdir()):
        if fichier.is_file() and fichier.suffix:
            plan.append((fichier, fichier.parent / fichier.suffix[1:].lower() / fichier.name))
    return plan


def appliquer(plan):
    for source, cible in plan:
        if cible.exists():
            print("Ignoré (existe déjà) :", cible)
            continue
        cible.parent.mkdir(exist_ok=True)
        source.rename(cible)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python trieur.py <dossier> [--appliquer]")
    else:
        plan = planifier(sys.argv[1])
        for source, cible in plan:
            print(f"{source.name} -> {cible.parent.name}/")
        if "--appliquer" in sys.argv:
            appliquer(plan)
