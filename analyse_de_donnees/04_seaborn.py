from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ici = Path(__file__).parent
(ici / "sorties").mkdir(exist_ok=True)
ventes = pd.read_csv(ici / "donnees" / "ventes.csv")
ventes["total"] = ventes["quantite"] * ventes["prix_unitaire"]

sns.set_theme()
sns.barplot(data=ventes, x="produit", y="total", hue="categorie",
            estimator="sum", errorbar=None)
plt.title("Chiffre d'affaires par produit")
plt.tight_layout()
plt.savefig(ici / "sorties" / "produits.png", dpi=120)
print("Image créée")
