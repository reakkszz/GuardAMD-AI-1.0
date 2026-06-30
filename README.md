# GuardAMD-AI-1.0
Machine learning-based decision support API for real-time Acid Mine Drainage prediction, risk assessment, and environmental mitigation planning in mining operations.

# 🌍 GuardAMD AI

AI system for predicting Acid Mine Drainage (AMD) risk using Machine Learning and environmental parameters.

---

## 🚀 Features

- AMD risk prediction (LOW / MEDIUM / HIGH)
- pH estimation model
- Lime dosage recommendation
- FastAPI backend
- Real-time inference via REST API

---

## 🧠 Tech Stack

- Python
- FastAPI
- Scikit-learn
- Pandas
- Joblib

---

## 📦 Project Structure

backend/
├── app/
│   ├── predicted.py
│   ├── risk_engine.py
│   ├── recommendation.py
│   ├── preprocessing.py
│   └── train_model.py
├── models/
├── data/

---

## 🚀 How to Run

```bash
uvicorn main:app --reload

http://127.0.0.1:8000/docs


API EXAMPLE
POST/PREDICT
{
  "ph": 6.7,
  "tss": 8,
  "debit": 120,
  "fe": 0.5,
  "mn": 0.2,
  "rainfall": 200
}

OUTPUT

{
  "predicted_ph": 6.49,
  "risk_level": "MEDIUM",
  "recommendation": "Siapkan pengondisian air.",
  "lime_dosage": "250 kg CaO"
}
