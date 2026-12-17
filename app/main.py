from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import pandas as pd
import joblib

from app.schemas import HouseFeatures

BASE_DIR = Path(__file__).resolve().parent.parent
model = joblib.load(BASE_DIR / "model.joblib")

app = FastAPI(title="California House Price API")

app.mount("/static", StaticFiles(directory=BASE_DIR / "app/static"), name="static")

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "app/static/index.html")

@app.get("/health")
def health():
    return {"status": "healthy", "model": "loaded"}

@app.post("/predict")
def predict(features: HouseFeatures):
    data = pd.DataFrame([{
        "MedInc": features.med_inc,
        "HouseAge": features.house_age,
        "AveRooms": features.ave_rooms,
        "AveBedrms": features.ave_bedrms,
        "Population": features.population,
        "AveOccup": features.ave_occup,
        "Latitude": features.latitude,
        "Longitude": features.longitude
    }])

    prediction = model.predict(data)[0] * 100000

    return {"predicted_price": round(float(prediction), 2), "currency": "USD"}
