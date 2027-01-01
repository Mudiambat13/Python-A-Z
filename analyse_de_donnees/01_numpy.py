import numpy as np

a = np.arange(1, 13).reshape(3, 4)
print(a, a.shape, a.dtype)
print(a[1], a[:, 2])                 # ligne 1, colonne 2
print(a * 10)                        # opérations vectorisées
print(a.sum(axis=0), a.mean(axis=1))
print(a[a % 2 == 0])                 # masque booléen
print(a.T @ a)                       # produit matriciel

generateur = np.random.default_rng(42)
echantillon = generateur.normal(loc=12, scale=3, size=1000)
print(echantillon.mean().round(2), echantillon.std().round(2))
