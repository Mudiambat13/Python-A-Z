"""Journal personnel dans un fichier texte."""
from datetime import datetime
from pathlib import Path

JOURNAL = Path(__file__).parent / "sorties" / "journal.txt"


def ajouter(message, chemin=JOURNAL):
    chemin.parent.mkdir(exist_ok=True)
    with chemin.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now():%Y-%m-%d %H:%M}] {message}\n")


def lire(chemin=JOURNAL):
    return chemin.read_text(encoding="utf-8").splitlines() if chemin.exists() else []


if __name__ == "__main__":
    ajouter(input("Votre note du jour : "))
    print("\n".join(lire()))
