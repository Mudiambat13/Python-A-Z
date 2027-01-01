"""Saisie validée avec nombre d'essais limité."""


def demander_entier(message, minimum, maximum, essais=3, lire=input):
    for _ in range(essais):
        try:
            valeur = int(lire(message))
        except ValueError:
            print("Entrez un nombre entier")
            continue
        if minimum <= valeur <= maximum:
            return valeur
        print(f"La valeur doit être entre {minimum} et {maximum}")
    raise RuntimeError("Trop d'essais")


if __name__ == "__main__":
    try:
        print("Note :", demander_entier("Note sur 20 : ", 0, 20))
    except RuntimeError as erreur:
        print(erreur)
