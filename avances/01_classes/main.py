from abc import ABC, abstractmethod
from dataclasses import dataclass


class Animal(ABC):
    """Classe abstraite : on ne peut pas l'instancier."""

    def __init__(self, nom):
        self.nom = nom

    @abstractmethod
    def parler(self):
        ...

    def __str__(self):
        return f"{self.nom} dit {self.parler()}"


class Chien(Animal):              # héritage
    def parler(self):
        return "Wouf"


class Chat(Animal):
    def parler(self):
        return "Miaou"


class Compte:
    def __init__(self, solde=0):
        self._solde = solde       # "_" : usage interne (encapsulation)

    @property
    def solde(self):
        return self._solde

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Montant positif attendu")
        self._solde += montant


@dataclass(order=True)
class Point:
    x: int = 0
    y: int = 0


for animal in (Chien("Rex"), Chat("Félix")):   # polymorphisme
    print(animal)

compte = Compte(100)
compte.deposer(50)
print(compte.solde)
print(Point(1, 2), Point(1, 2) == Point(1, 2), Point(1, 2) < Point(2, 0))
