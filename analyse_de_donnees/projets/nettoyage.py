"""Nettoyer des données sales."""
import pandas as pd


def nettoyer(df):
    df = df.copy()
    df["nom"] = df["nom"].str.strip().str.title()
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df = df.dropna(subset=["nom"]).drop_duplicates(subset=["nom"])
    df["age"] = df["age"].fillna(df["age"].median()).astype(int)
    return df.reset_index(drop=True)


if __name__ == "__main__":
    brut = pd.DataFrame({"nom": [" ana ", "ANA", "ben", None],
                         "age": ["20", "20", "inconnu", "30"]})
    print(nettoyer(brut))
