# ************************
# GuardAMD AI
# Model Training Pipeline
# ************************

# 1. Import Library

import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "amd_dataset.csv"
MODEL_PATH = BASE_DIR / "models" / "amd_rf_model.pkl"

def train_model():

    df = pd.read_csv(DATA_PATH)

    print(f"Jumlah Data : {len(df)}")

# 3. Memisahkan Features dan Target
    X = df[
        [
            "ph",
            "tss",
            "debit",
            "fe",
            "mn",
            "rainfall"
        ]
    ]

    y = df["next_ph"]

# 4. Split Train dan Test Set
    X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
    print(f"Training data : {len(X_train)}")
    print(f"Testing data  : {len(X_test)}")
# 5. Training Random Forest
    model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
    model.fit(X_train, y_train)

    print("Model berhasil dilatih.")
# 6. Evaluasi Model
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)

    print(f"Train R² Score : {train_score:.4f}")
    print(f"Test R² Score  : {test_score:.4f}")

# 7. Simpan Model
    joblib.dump(model, MODEL_PATH)
    if MODEL_PATH.exists():
        print("Model berhasil disimpan.")
    else:
        print("Gagal menyimpan model.")
        
if __name__ == "__main__":
    train_model()