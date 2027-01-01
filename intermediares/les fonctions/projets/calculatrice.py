"""Calculatrice à base de fonctions."""
import operator

OPERATIONS = {"+": operator.add, "-": operator.sub,
              "*": operator.mul, "/": operator.truediv}


def calculer(a, symbole, b):
    if symbole not in OPERATIONS:
        raise ValueError(f"Opérateur inconnu : {symbole}")
    if symbole == "/" and b == 0:
        raise ValueError("Division par zéro")
    return OPERATIONS[symbole](a, b)


if __name__ == "__main__":
    while True:
        saisie = input("Calcul (ex: 3 + 4) ou q : ")
        if saisie == "q":
            break
        try:
            a, symbole, b = saisie.split()
            print(calculer(float(a), symbole, float(b)))
        except ValueError as erreur:
            print("Erreur :", erreur)
