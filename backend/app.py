from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import pipeline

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

# Load AI model
classifier = pipeline("sentiment-analysis")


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


@app.post("/predict", response_model=PredictionResponse)
def predict(review: Review):

    result = classifier(review.text)

    return {
        "prediction": result[0]["label"],
        "confidence": result[0]["score"]
    }