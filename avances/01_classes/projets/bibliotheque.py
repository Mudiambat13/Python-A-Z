"""Gestion d'une bibliothèque : composition d'objets."""
from dataclasses import dataclass


@dataclass
class Livre:
    titre: str
    auteur: str
    disponible: bool = True


class Bibliotheque:
    def __init__(self):
        self.livres = {}

    def ajouter(self, livre):
        self.livres[livre.titre.lower()] = livre

    def emprunter(self, titre):
        livre = self.livres.get(titre.lower())
        if livre is None or not livre.disponible:
            return False
        livre.disponible = False
        return True

    def rendre(self, titre):
        self.livres[titre.lower()].disponible = True

    def disponibles(self):
        return [l.titre for l in self.livres.values() if l.disponible]


if __name__ == "__main__":
    biblio = Bibliotheque()
    biblio.ajouter(Livre("Une si longue lettre", "Mariama Bâ"))
    biblio.ajouter(Livre("L'Enfant noir", "Camara Laye"))
    biblio.emprunter("l'enfant noir")
    print(biblio.disponibles())
