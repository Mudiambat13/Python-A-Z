"""Former des équipes au hasard (module random)."""
import random


def former_equipes(noms, nombre, graine=None):
    melange = list(noms)
    random.Random(graine).shuffle(melange)
    return [melange[i::nombre] for i in range(nombre)]


if __name__ == "__main__":
    noms = ["Ana", "Ben", "Chloé", "David", "Esther", "Fiston", "Grâce"]
    for i, equipe in enumerate(former_equipes(noms, 2), 1):
        print(f"Équipe {i} : {', '.join(equipe)}")
