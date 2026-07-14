# Shubhi's AI

A sentiment analysis web application built using FastAPI, Hugging Face Transformers, and Streamlit.

## Features

- AI-powered sentiment analysis
- FastAPI backend
- Streamlit frontend
- Real-time prediction
- Confidence score

## Project Structure

AI_Sentiment_WebAPP

 backend
  app.py
    ui.py
   venv
 README.md


## Installation

Navigate to the backend folder

bash
cd backend


Activate the virtual environment

bash
source venv/bin/activate

Install dependencies

bash
pip install fastapi uvicorn streamlit transformers requests torch

## Running the Backend

bash
uvicorn app:app --reload

Backend runs on

http://127.0.0.1:8000

http://127.0.0.1:8000/docs


## Running the Frontend

Open another terminal

bash
cd backend


Activate the environment

bash
source venv/bin/activate


Run Streamlit

bash
streamlit run ui.py

Frontend runs on

http://localhost:8501


## Technologies Used

- Python
- FastAPI
- Streamlit
- Hugging Face Transformers
- Requests