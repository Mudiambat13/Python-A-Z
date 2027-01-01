"""Générateur de mots de passe avec le module secrets."""
import secrets
import string


def generer(longueur=16):
    if longueur < 4:
        raise ValueError("Longueur minimale : 4")
    groupes = (string.ascii_lowercase, string.ascii_uppercase,
               string.digits, string.punctuation)
    caracteres = [secrets.choice(g) for g in groupes]
    tous = "".join(groupes)
    caracteres += [secrets.choice(tous) for _ in range(longueur - 4)]
    secrets.SystemRandom().shuffle(caracteres)
    return "".join(caracteres)


if __name__ == "__main__":
    print(generer())
