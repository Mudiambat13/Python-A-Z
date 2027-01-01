# Python de A à Z

![Python 3.10](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)

Un cours de Python en français, du débutant à l'expert. Chaque thème contient une leçon exécutable, des exercices et trois projets.

## Parcours

| # | Thème | Leçon | Projets |
|---|-------|-------|---------|
| 1 | Variables, chaînes, saisie | [variables](Debutants/variables), [strings](Debutants/les%20strings), [saisie](Debutants/boite%20de%20dialogue) | [Debutants/projects](Debutants/projects) |
| 2 | Opérations | [operations](Debutants/operations) | [Debutants/projects](Debutants/projects) |
| - | Conditions (10 exercices corrigés) et boucles | [conditions](intermediares/les%20conditions), [boucles](intermediares/les%20boucles) | |
| 3 | Structures de données | [listes](intermediares/les%20listes), [dictionnaires](intermediares/dictionnaire), [tuples et ensembles](intermediares/les%20tuples%20et%20ensembles) | [intermediares/projets](intermediares/projets) |
| 4 | Méthodes | [chaînes](intermediares/methodes%20de%20strings), [listes](intermediares/les%20listes/liste.md), [dictionnaires](intermediares/dictionnaire/dictionary.md) | [intermediares/projets](intermediares/projets) |
| 5 | Fonctions | [fonctions](intermediares/les%20fonctions) | [projets](intermediares/les%20fonctions/projets) |
| 6 | Classes | [01_classes](avances/01_classes) | [projets](avances/01_classes/projets) |
| 7 | Exceptions | [02_exceptions](avances/02_exceptions) | [projets](avances/02_exceptions/projets) |
| 8 | Modules | [03_modules](avances/03_modules) | [projets](avances/03_modules/projets) |
| 9 | Fichiers | [04_fichiers](avances/04_fichiers) | [projets](avances/04_fichiers/projets) |
| 10 | SQLite | [05_sqlite](avances/05_sqlite) | [projets](avances/05_sqlite/projets) |
| 11 | Flask et FastAPI | [06_web](avances/06_web) | [projets](avances/06_web/projets) |
| 12 | Expert : décorateurs, générateurs, typage, asyncio | [expert](expert) | [projets](expert/projets) |
| 13 | Analyse de données : NumPy, Pandas, Matplotlib, Seaborn | [analyse_de_donnees](analyse_de_donnees) | [projets](analyse_de_donnees/projets) |

Les thèmes 3 et 4 partagent les mêmes trois projets, comme les thèmes 1 et 2.

## Installation

Python 3.10 ou plus récent.

```bash
git clone https://github.com/Mudiambat13/Python-A-Z.git
cd Python-A-Z
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Utilisation

```bash
python avances/01_classes/main.py     # lancer une leçon
pytest -q                             # vérifier tout le cours
```

Le niveau débutant et intermédiaire n'a besoin d'aucune bibliothèque externe.

## Authors

- [@Mudiambat13](https://www.github.com/Mudiambat13)


## Documentation
Les différentes documentations officielles

[Python](https://docs.python.org/3/)

[Pandas](https://pandas.pydata.org/) 

[Numpy](https://numpy.org/) 

[Matplotlib](https://matplotlib.org/) 

[Seaborn](https://seaborn.pydata.org/)
