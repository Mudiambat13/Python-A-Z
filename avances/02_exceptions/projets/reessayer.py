"""Réessayer une opération instable avec journalisation."""
import logging
import time

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")


def reessayer(operation, essais=3, delai=0.1):
    for numero in range(1, essais + 1):
        try:
            return operation()
        except ConnectionError as erreur:
            logging.warning("Essai %d échoué : %s", numero, erreur)
            if numero == essais:
                raise
            time.sleep(delai * numero)


def faire_operation_instable(echecs=2):
    compteur = {"n": 0}

    def operation():
        compteur["n"] += 1
        if compteur["n"] <= echecs:
            raise ConnectionError("réseau coupé")
        return "succès"

    return operation


if __name__ == "__main__":
    print(reessayer(faire_operation_instable()))
