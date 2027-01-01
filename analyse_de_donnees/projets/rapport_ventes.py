"""Rapport mensuel des ventes, exporté en CSV."""
from pathlib import Path

import pandas as pd

ICI = Path(__file__).parent


def rapport(ventes):
    ventes = ventes.assign(total=ventes.quantite * ventes.prix_unitaire,
                           mois=ventes.date.dt.strftime("%Y-%m"))
    return ventes.pivot_table(index="mois", columns="categorie",
                              values="total", aggfunc="sum", fill_value=0).round(2)


if __name__ == "__main__":
    donnees = pd.read_csv(ICI.parent / "donnees" / "ventes.csv", parse_dates=["date"])
    resultat = rapport(donnees)
    (ICI / "sorties").mkdir(exist_ok=True)
    resultat.to_csv(ICI / "sorties" / "rapport.csv")
    print(resultat)
