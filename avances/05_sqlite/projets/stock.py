"""Stock d'une boutique avec ventes transactionnelles."""
import sqlite3


def creer(chemin=":memory:"):
    base = sqlite3.connect(chemin)
    base.executescript("""
        CREATE TABLE IF NOT EXISTS produit (
            nom TEXT PRIMARY KEY, prix REAL, quantite INTEGER CHECK (quantite >= 0));
        CREATE TABLE IF NOT EXISTS vente (
            id INTEGER PRIMARY KEY, produit TEXT, quantite INTEGER, total REAL);
    """)
    return base


def ajouter(base, nom, prix, quantite):
    with base:
        base.execute("INSERT INTO produit VALUES (?, ?, ?)", (nom, prix, quantite))


def vendre(base, nom, quantite):
    if quantite <= 0:
        raise ValueError("Quantité invalide")
    with base:
        curseur = base.execute(
            "UPDATE produit SET quantite = quantite - ? WHERE nom = ? AND quantite >= ?",
            (quantite, nom, quantite))
        if curseur.rowcount == 0:
            raise ValueError("Stock insuffisant ou produit inconnu")
        base.execute("INSERT INTO vente (produit, quantite, total) "
                     "SELECT nom, ?, prix * ? FROM produit WHERE nom = ?",
                     (quantite, quantite, nom))


if __name__ == "__main__":
    base = creer()
    ajouter(base, "savon", 1.5, 10)
    vendre(base, "savon", 3)
    print(base.execute("SELECT * FROM vente").fetchall())
