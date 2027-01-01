"""Statistiques sur un texte (chaînes, ensembles, dictionnaires)."""


def analyser(texte):
    mots = [m.strip(".,;:!?\"'()").lower() for m in texte.split()]
    mots = [m for m in mots if m]
    frequences = {}
    for mot in mots:
        frequences[mot] = frequences.get(mot, 0) + 1
    top = sorted(frequences.items(), key=lambda p: (-p[1], p[0]))[:3]
    return {"mots": len(mots), "uniques": len(set(mots)), "top": top}


if __name__ == "__main__":
    print(analyser(input("Votre texte : ")))
