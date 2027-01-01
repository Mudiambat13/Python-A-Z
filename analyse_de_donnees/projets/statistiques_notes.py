"""Analyser des notes avec NumPy et Matplotlib."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def resumer(notes):
    notes = np.asarray(notes, dtype=float)
    return {"moyenne": float(notes.mean()), "mediane": float(np.median(notes)),
            "reussite": float((notes >= 10).mean())}


if __name__ == "__main__":
    notes = np.random.default_rng(0).normal(12, 3, 200).clip(0, 20)
    print(resumer(notes))
    sorties = Path(__file__).parent / "sorties"
    sorties.mkdir(exist_ok=True)
    plt.hist(notes, bins=20)
    plt.savefig(sorties / "notes.png")
