# Nombre de jours dans un mois
mois = int(input("Numéro du mois (1-12) : "))

if mois == 2:
    annee = int(input("Année : "))
    bissextile = (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0
    print(29 if bissextile else 28, "jours")
elif mois in (4, 6, 9, 11):
    print("30 jours")
elif mois in (1, 3, 5, 7, 8, 10, 12):
    print("31 jours")
else:
    print("Mois invalide")
