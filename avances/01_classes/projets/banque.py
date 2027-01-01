"""Mini banque : héritage et exceptions personnalisées."""


class SoldeInsuffisant(Exception):
    pass


class Compte:
    def __init__(self, titulaire, solde=0.0):
        self.titulaire = titulaire
        self.solde = solde
        self.historique = []

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Montant invalide")
        self.solde += montant
        self.historique.append(("dépôt", montant))

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Montant invalide")
        if montant > self.solde:
            raise SoldeInsuffisant(f"Solde disponible : {self.solde}")
        self.solde -= montant
        self.historique.append(("retrait", montant))

    def virer(self, montant, destinataire):
        self.retirer(montant)
        destinataire.deposer(montant)


class CompteEpargne(Compte):
    taux = 0.03

    def appliquer_interets(self):
        if self.solde > 0:
            self.deposer(self.solde * self.taux)


if __name__ == "__main__":
    a = Compte("Ana", 500)
    b = CompteEpargne("Ben", 1000)
    a.virer(200, b)
    b.appliquer_interets()
    print(a.solde, b.solde)
    try:
        a.retirer(10_000)
    except SoldeInsuffisant as erreur:
        print(erreur)
