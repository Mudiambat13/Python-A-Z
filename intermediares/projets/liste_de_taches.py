"""Gestionnaire de tâches (listes et dictionnaires)."""


def afficher(taches):
    if not taches:
        print("Aucune tâche")
    for i, tache in enumerate(taches, 1):
        etat = "x" if tache["faite"] else " "
        print(f"{i}. [{etat}] {tache['titre']}")


def main():
    taches = []
    while True:
        choix = input("\n1.Ajouter 2.Voir 3.Terminer 4.Supprimer 0.Quitter : ")
        if choix == "0":
            break
        if choix == "1":
            taches.append({"titre": input("Titre : "), "faite": False})
        elif choix == "2":
            afficher(taches)
        elif choix in ("3", "4"):
            numero = input("Numéro : ")
            if not (numero.isdigit() and 1 <= int(numero) <= len(taches)):
                print("Numéro invalide")
            elif choix == "3":
                taches[int(numero) - 1]["faite"] = True
            else:
                taches.pop(int(numero) - 1)
        else:
            print("Choix inconnu")


if __name__ == "__main__":
    main()
