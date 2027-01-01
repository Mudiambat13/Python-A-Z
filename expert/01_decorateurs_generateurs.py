import functools
from contextlib import contextmanager


def journaliser(fonction):
    @functools.wraps(fonction)          # conserve le nom et la docstring
    def enveloppe(*args, **kwargs):
        resultat = fonction(*args, **kwargs)
        print(f"{fonction.__name__}{args} -> {resultat}")
        return resultat
    return enveloppe


@journaliser
def carre(n):
    return n * n


@functools.lru_cache(maxsize=None)      # mémorise les résultats
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def pairs():
    """Générateur infini : les valeurs sont produites à la demande."""
    n = 0
    while True:
        yield n
        n += 2


@contextmanager
def balise(nom):
    print(f"<{nom}>")
    try:
        yield
    finally:
        print(f"</{nom}>")


carre(4)
print(fibonacci(80))
generateur = pairs()
print([next(generateur) for _ in range(5)])
with balise("p"):
    print("contenu")
