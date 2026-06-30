from fastapi import FastAPI


from predicted import predict_ph
from risk_engine import calculate_risk
from recommendation import get_recommendation
from pydantic import BaseModel

app = FastAPI(
    title="GuardAMD AI API",
    version="1.0.0",
    description="Backend API untuk prediksi Air Asam Tambang menggunakan Machine Learning."

)

class PredictionInput(BaseModel):

    ph: float
    tss: float
    debit: float
    fe: float
    mn: float
    rainfall: float

@app.get("/")
def root():
    return {
        "message": "GuardAMD AI API Running"
    }

@app.post("/predict")
def predict(input: PredictionInput):

    predicted_ph = predict_ph(
        input.ph,
        input.tss,
        input.debit,
        input.fe,
        input.mn,
        input.rainfall
    )

    risk_level = calculate_risk(predicted_ph)

    recommendation, lime_dosage = get_recommendation(risk_level)

    return {
        "predicted_ph": round(predicted_ph, 2),
        "risk_level": risk_level,
        "recommendation": recommendation,
        "lime_dosage": lime_dosage
    }