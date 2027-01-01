"""Distributeur automatique avec exceptions métier."""


class ErreurDistributeur(Exception):
    pass


class ProduitIndisponible(ErreurDistributeur):
    pass


class ArgentInsuffisant(ErreurDistributeur):
    pass


STOCK = {"eau": [500, 3], "jus": [1500, 1]}   # prix en CDF, quantité


def acheter(stock, produit, argent):
    if produit not in stock or stock[produit][1] == 0:
        raise ProduitIndisponible(produit)
    prix = stock[produit][0]
    if argent < prix:
        raise ArgentInsuffisant(f"Il manque {prix - argent} CDF")
    stock[produit][1] -= 1
    return argent - prix


if __name__ == "__main__":
    for produit, argent in (("eau", 1000), ("jus", 500), ("thé", 900)):
        try:
            print("Monnaie :", acheter(STOCK, produit, argent))
        except ErreurDistributeur as erreur:
            print(type(erreur).__name__, erreur)
