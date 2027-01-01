import sqlite3

connexion = sqlite3.connect(":memory:")       # ou "ecole.db"
connexion.row_factory = sqlite3.Row

with connexion:                               # valide ou annule la transaction
    connexion.execute(
        "CREATE TABLE eleve (id INTEGER PRIMARY KEY, nom TEXT NOT NULL, note REAL)")
    # Toujours des "?" : protège contre l'injection SQL
    connexion.executemany("INSERT INTO eleve (nom, note) VALUES (?, ?)",
                          [("Ana", 15), ("Ben", 9), ("Chloé", 17)])
    connexion.execute("UPDATE eleve SET note = ? WHERE nom = ?", (11, "Ben"))
    connexion.execute("DELETE FROM eleve WHERE note < ?", (10,))

for ligne in connexion.execute("SELECT * FROM eleve ORDER BY note DESC"):
    print(dict(ligne))
print(connexion.execute("SELECT AVG(note) FROM eleve").fetchone()[0])
connexion.close()
