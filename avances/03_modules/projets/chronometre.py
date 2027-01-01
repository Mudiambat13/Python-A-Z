"""Mesurer la vitesse de deux approches (module timeit)."""
import timeit


def avec_boucle(n=1000):
    resultat = []
    for i in range(n):
        resultat.append(i * i)
    return resultat


def avec_comprehension(n=1000):
    return [i * i for i in range(n)]


if __name__ == "__main__":
    for fonction in (avec_boucle, avec_comprehension):
        duree = timeit.timeit(fonction, number=1000)
        print(f"{fonction.__name__:<20}{duree:.3f} s")
