class AgeInvalide(ValueError):
    """Exception personnalisée."""


def lire_age(texte):
    try:
        age = int(texte)
    except ValueError as erreur:
        raise AgeInvalide(f"'{texte}' n'est pas un nombre") from erreur
    if not 0 <= age <= 130:
        raise AgeInvalide(f"Âge hors limites : {age}")
    return age


for essai in ("25", "abc", "-3"):
    try:
        age = lire_age(essai)
    except AgeInvalide as erreur:
        print("Erreur :", erreur)
    else:                     # exécuté s'il n'y a pas d'erreur
        print("Âge :", age)
    finally:                  # toujours exécuté
        print("--- fin de l'essai")

try:
    [1, 2][5]
except (IndexError, KeyError) as erreur:
    print(type(erreur).__name__, erreur)
