# Variables : fabriquer une carte d'identité
nom = input("Nom : ").strip().title()
metier = input("Métier : ").strip()
ville = input("Ville : ").strip().title()

ligne = "+" + "-" * 32 + "+"
print(ligne)
for champ, valeur in (("Nom", nom), ("Métier", metier), ("Ville", ville)):
    print(f"| {champ:<7}: {valeur:<22} |")
print(ligne)
