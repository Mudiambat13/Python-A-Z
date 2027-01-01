"""Notes d'élèves : jointure et agrégation."""
import sqlite3


def creer():
    base = sqlite3.connect(":memory:")
    base.execute("PRAGMA foreign_keys = ON")
    base.executescript("""
        CREATE TABLE eleve (id INTEGER PRIMARY KEY, nom TEXT UNIQUE);
        CREATE TABLE note (eleve_id INTEGER REFERENCES eleve(id), valeur REAL);
    """)
    return base


def noter(base, nom, valeur):
    with base:
        base.execute("INSERT OR IGNORE INTO eleve (nom) VALUES (?)", (nom,))
        base.execute("INSERT INTO note SELECT id, ? FROM eleve WHERE nom = ?",
                     (valeur, nom))


def classement(base):
    return base.execute("""
        SELECT nom, ROUND(AVG(valeur), 2) AS moyenne
        FROM eleve JOIN note ON note.eleve_id = eleve.id
        GROUP BY eleve.id ORDER BY moyenne DESC
    """).fetchall()


if __name__ == "__main__":
    base = creer()
    for nom, valeur in (("Ana", 14), ("Ben", 12), ("Ana", 18)):
        noter(base, nom, valeur)
    print(classement(base))
