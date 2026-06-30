import joblib
import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "amd_rf_model.pkl"

def load_model():
    model = joblib.load(MODEL_PATH)
    return model


def predict_ph(
    ph,
    tss,
    debit,
    fe,
    mn,
    rainfall
):
    model = load_model()
    input_data = pd.DataFrame([
    {
        "ph": ph,
        "tss": tss,
        "debit": debit,
        "fe": fe,
        "mn": mn,
        "rainfall": rainfall
    }
])
    prediction = model.predict(input_data)

    predicted_ph = prediction[0]

    return predicted_ph

if __name__ == "__main__":
    result = predict_ph(
        ph=6.5,
        tss=80,
        debit=120,
        fe=2.0,
        mn=1.0,
        rainfall=15
    )

    print(f"Predicted pH : {result:.2f}")