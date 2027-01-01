"""Chiffrement de César (pédagogique, pas sécurisé)."""
import string


def chiffrer(texte, cle):
    resultat = []
    for c in texte:
        for alphabet in (string.ascii_lowercase, string.ascii_uppercase):
            if c in alphabet:
                c = alphabet[(alphabet.index(c) + cle) % 26]
                break
        resultat.append(c)
    return "".join(resultat)


def dechiffrer(texte, cle):
    return chiffrer(texte, -cle)


if __name__ == "__main__":
    secret = chiffrer("Bonjour Kolwezi", 3)
    print(secret, "->", dechiffrer(secret, 3))
