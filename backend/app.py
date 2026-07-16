from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import pipeline
import json
import os
from datetime import datetime

app = FastAPI(
    title="Shubhi's AI Studio",
    description="AI Sentiment Analysis API",
    version="1.0"
)

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Load the Hugging Face sentiment analysis model once when the server starts
# Load AI model
classifier = pipeline("sentiment-analysis")

# ---------- History File ----------

HISTORY_FILE = "history.json"

def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r") as file:
        return json.load(file)

def save_history(history):

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)

# ---------- Request Model ----------

class Review(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    prediction: str
    confidence: float


@app.get("/")
def home():
    return {
        "message": "Welcome to Shubhi's AI Studio"
    }

# Perform sentiment prediction using the Hugging Face model
@app.post("/predict", response_model=PredictionResponse)
def predict(review: Review):

    # Handle empty input
    if review.text.strip() == "":
        return {
            "prediction": "INVALID INPUT",
            "confidence": 0.0
        }

    result = classifier(review.text)

    history = load_history()

    history.append(
        {
            "text": review.text,
            "prediction": result[0]["label"],
            "confidence": result[0]["score"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    )

    save_history(history)

    return {
        "prediction": result[0]["label"],
        "confidence": result[0]["score"]
    }
@app.get("/history")
def get_history():
    return load_history()