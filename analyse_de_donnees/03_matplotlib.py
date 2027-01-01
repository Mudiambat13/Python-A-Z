from pathlib import Path

import matplotlib
matplotlib.use("Agg")                # génère des images sans fenêtre
import matplotlib.pyplot as plt

sorties = Path(__file__).parent / "sorties"
sorties.mkdir(exist_ok=True)

mois = ["Jan", "Fév", "Mar"]
ventes = [70.6, 93.4, 97.9]

figure, (gauche, droite) = plt.subplots(1, 2, figsize=(10, 4))
gauche.plot(mois, ventes, marker="o")
gauche.set_title("Évolution")
droite.bar(mois, ventes)
droite.set_title("Comparaison")
figure.tight_layout()
figure.savefig(sorties / "ventes.png", dpi=120)
print("Image :", sorties / "ventes.png")
