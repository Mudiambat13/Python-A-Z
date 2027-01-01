def additionner(a, b=0):
    """Retourne la somme de a et b (b vaut 0 par défaut)."""
    return a + b


def moyenne(*notes):
    """*notes reçoit un nombre variable d'arguments."""
    return sum(notes) / len(notes) if notes else 0


def profil(**infos):
    """**infos reçoit des arguments nommés sous forme de dictionnaire."""
    return ", ".join(f"{cle}={valeur}" for cle, valeur in infos.items())


def factorielle(n):
    """Fonction récursive."""
    return 1 if n <= 1 else n * factorielle(n - 1)


print(additionner(2, 3), additionner(5))
print(moyenne(12, 15, 18))
print(profil(nom="Sarah", ville="Kolwezi"))
print(factorielle(5))

# Fonction anonyme, map, filter, sorted
nombres = [5, 2, 8, 1]
print(list(map(lambda n: n * 2, nombres)))
print(list(filter(lambda n: n % 2 == 0, nombres)))
print(sorted(["bb", "a", "ccc"], key=len))
