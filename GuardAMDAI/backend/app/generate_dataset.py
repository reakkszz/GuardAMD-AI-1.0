import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "amd_dataset.csv"

def generate_dataset():
    np.random.seed(42) 
    n_samples = 300

    ph = np.random.uniform(5.5, 7.5, n_samples)
    tss = np.random.uniform(10, 150, n_samples)
    debit = np.random.uniform(50, 200, n_samples)
    fe = np.random.uniform(0.5, 5.0, n_samples)
    mn = np.random.uniform(0.1, 3.0, n_samples)
    rainfall = np.random.uniform(0, 50, n_samples)

    noise = np.random.normal(0, 0.05, n_samples)

    next_pH = (
        ph
        - (rainfall * 0.006)
        - (fe * 0.10)
        -(mn * 0.05)
        + (debit * 0.001)
        + noise
    )

    next_pH = np.clip(next_pH, 3.0, 8.5)

    df = pd.DataFrame ({
        "ph": ph,
        "tss": tss,
        "debit": debit,
        "fe": fe,
        "mn": mn,
        "rainfall": rainfall,
        "next_ph": next_pH
    })

    print(df.head())

    df.to_csv(DATA_PATH, index=False)

    print("Dataset berhasil dibuat")

if __name__ == "__main__":
    generate_dataset()


