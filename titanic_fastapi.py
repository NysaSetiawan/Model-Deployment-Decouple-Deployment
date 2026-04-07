from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path

PKL_PATH = Path("artifacts/pipeline.pkl")

if not PKL_PATH.exists():
    raise Exception("pipeline.pkl tidak ditemukan di artifacts")

model = joblib.load(PKL_PATH)

app = FastAPI(title="Spaceship Titanic API")

class PassengerInput(BaseModel):
    PassengerId: str
    HomePlanet: str
    CryoSleep: bool
    Cabin: str
    Destination: str
    Age: float
    VIP: bool
    RoomService: float
    FoodCourt: float
    ShoppingMall: float
    Spa: float
    VRDeck: float
    Name: str

# ── Endpoint ─────────────────────────────────────────────
@app.get("/")
def home():
    return {"message": "Spaceship Titanic API running"}

@app.post("/predict")
def predict(data: PassengerInput):
    df = pd.DataFrame([data.model_dump()])

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]

    return {
        "prediction": int(prediction),
        "probability": float(probability),
        "result": "Transported" if prediction == 1 else "Not Transported"
    }