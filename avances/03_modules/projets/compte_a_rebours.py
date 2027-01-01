"""Nombre de jours avant une date (module datetime)."""
from datetime import date


def jours_restants(cible, aujourdhui=None):
    return (cible - (aujourdhui or date.today())).days


if __name__ == "__main__":
    saisie = input("Date (AAAA-MM-JJ) : ")
    print(jours_restants(date.fromisoformat(saisie)), "jours")
