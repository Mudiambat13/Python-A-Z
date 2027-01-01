"""Répertoire téléphonique (dictionnaires)."""


def main():
    contacts = {}
    while True:
        choix = input("\n1.Ajouter 2.Chercher 3.Lister 0.Quitter : ")
        if choix == "0":
            break
        if choix == "1":
            nom = input("Nom : ").strip().lower()
            contacts[nom] = input("Téléphone : ").strip()
        elif choix == "2":
            nom = input("Nom : ").strip().lower()
            print(contacts.get(nom, "Contact introuvable"))
        elif choix == "3":
            for nom, numero in sorted(contacts.items()):
                print(f"{nom.title():<20}{numero}")


if __name__ == "__main__":
    main()
