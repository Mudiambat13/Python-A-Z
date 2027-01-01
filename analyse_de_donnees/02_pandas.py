from pathlib import Path

import pandas as pd

ventes = pd.read_csv(Path(__file__).parent / "donnees" / "ventes.csv",
                     parse_dates=["date"])
print(ventes.head())
print(ventes.describe())

ventes["total"] = ventes["quantite"] * ventes["prix_unitaire"]
print(ventes[ventes["total"] > 25])
print(ventes.groupby("categorie")["total"].sum())
print(ventes.groupby(ventes["date"].dt.to_period("M"))["total"].sum())
print(ventes.pivot_table(index="produit", values="total", aggfunc=["sum", "mean"]))
