"""Pipeline de traitement avec des générateurs."""


def lire(lignes):
    for ligne in lignes:
        yield ligne.strip()


def filtrer(lignes, mot):
    return (l for l in lignes if mot in l)


def montants(lignes):
    for ligne in lignes:
        yield float(ligne.rsplit(" ", 1)[-1])


if __name__ == "__main__":
    journal = ["vente savon 3.5", "achat riz 20", "vente huile 6"]
    print(sum(montants(filtrer(lire(journal), "vente"))))
