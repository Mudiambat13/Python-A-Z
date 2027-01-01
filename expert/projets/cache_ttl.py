"""Décorateur de cache avec expiration."""
import functools
import time


def cache_ttl(secondes, horloge=time.monotonic):
    def decorateur(fonction):
        memoire = {}

        @functools.wraps(fonction)
        def enveloppe(*args):
            maintenant = horloge()
            if args in memoire and maintenant - memoire[args][0] < secondes:
                return memoire[args][1]
            valeur = fonction(*args)
            memoire[args] = (maintenant, valeur)
            return valeur

        return enveloppe

    return decorateur


@cache_ttl(5)
def lent(n):
    time.sleep(0.2)
    return n * 2


if __name__ == "__main__":
    print(lent(3), lent(3))
