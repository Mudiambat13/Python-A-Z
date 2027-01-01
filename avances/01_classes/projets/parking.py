"""Parking : états et calcul de tarif."""


class Parking:
    TARIF_HORAIRE = 2.0

    def __init__(self, places):
        self.places = places
        self.vehicules = {}          # plaque -> heure d'entrée

    def entrer(self, plaque, heure):
        if plaque in self.vehicules:
            raise ValueError("Véhicule déjà présent")
        if len(self.vehicules) >= self.places:
            raise RuntimeError("Parking complet")
        self.vehicules[plaque] = heure

    def sortir(self, plaque, heure):
        entree = self.vehicules.pop(plaque)
        return max(1, heure - entree) * self.TARIF_HORAIRE

    @property
    def libres(self):
        return self.places - len(self.vehicules)


if __name__ == "__main__":
    parking = Parking(2)
    parking.entrer("AB-123", 8)
    print(parking.libres, parking.sortir("AB-123", 11))
