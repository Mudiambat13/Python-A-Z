"""Liste de tâches persistante (CRUD)."""
import sqlite3
from pathlib import Path


def ouvrir(chemin=Path(__file__).with_name("taches.db")):
    base = sqlite3.connect(chemin)
    base.execute("CREATE TABLE IF NOT EXISTS tache "
                 "(id INTEGER PRIMARY KEY, titre TEXT NOT NULL, faite INTEGER DEFAULT 0)")
    return base


def ajouter(base, titre):
    with base:
        return base.execute("INSERT INTO tache (titre) VALUES (?)", (titre,)).lastrowid


def terminer(base, identifiant):
    with base:
        base.execute("UPDATE tache SET faite = 1 WHERE id = ?", (identifiant,))


def lister(base):
    return base.execute("SELECT id, titre, faite FROM tache ORDER BY id").fetchall()


if __name__ == "__main__":
    base = ouvrir()
    titre = input("Nouvelle tâche (vide pour ignorer) : ").strip()
    if titre:
        ajouter(base, titre)
    for ligne in lister(base):
        print(ligne)
