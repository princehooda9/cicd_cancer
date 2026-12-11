"""FastAPI backend: serves predictions from the trained model and the frontend."""
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.config import MODEL_PATH
from src.data import load_data
from src.model import train_model

app = FastAPI(title="Cancer Classifier API")
FRONTEND = Path(__file__).resolve().parent.parent / "frontend" / "index.html"

X, y, FEATURES, TARGETS = load_data()
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else train_model(save=True)[0]


class Features(BaseModel):
    features: list[float]


@app.get("/")
def home():
    return FileResponse(FRONTEND)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/features")
def features():
    return {"features": FEATURES}


@app.get("/sample/{label}")
def sample(label: str):
    if label not in TARGETS:
        raise HTTPException(404, f"label must be one of {TARGETS}")
    idx = list(y).index(TARGETS.index(label))
    return {"label": label, "features": X[idx].tolist()}


@app.post("/predict")
def predict(data: Features):
    if len(data.features) != len(FEATURES):
        raise HTTPException(422, f"expected {len(FEATURES)} features")
    proba = model.predict_proba([data.features])[0]
    pred = int(proba.argmax())
    return {"prediction": TARGETS[pred], "confidence": round(float(proba[pred]), 4)}
