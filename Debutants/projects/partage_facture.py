# Opérations : partager une facture avec pourboire
total = float(input("Montant de la facture : "))
pourboire = float(input("Pourboire en % : "))
personnes = int(input("Nombre de personnes : "))

if personnes <= 0:
    print("Il faut au moins une personne")
else:
    final = total * (1 + pourboire / 100)
    print(f"Total : {final:.2f}, par personne : {final / personnes:.2f}")
