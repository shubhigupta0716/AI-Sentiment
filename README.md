# AI Sentiment Analyzer

An AI-powered sentiment analysis web application built using React, FastAPI, Hugging Face Transformers, and Streamlit.

## Project Summary

This project predicts the sentiment of user-entered text using a Hugging Face transformer model. The application features a React frontend, a FastAPI backend, a Streamlit interface, prediction history, and a scalable architecture roadmap for future enterprise deployment.

## Features

- AI-powered sentiment prediction
- React dashboard
- FastAPI backend
- Streamlit interface
- Prediction history
- JSON-based storage
- Error handling
- Loading indicators
- Environment variable support

## Quick Start

### Backend

cd backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn app:app --reload

### Frontend

cd frontend

npm install

npm run dev

### Streamlit

cd backend

streamlit run ui.py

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



## Tech Stack

Frontend
- React
- Axios
- Vite

Backend
- FastAPI
- Pydantic
- Transformers
- PyTorch

AI
- Hugging Face
- DistilBERT

Other
- Git
- GitHub
- Streamlitx

# Project Charter

## Project Name

Shubhi's AI 

## Current Baseline

The application currently allows users to:

- Enter text for sentiment analysis.
- Send requests to a FastAPI backend.
- Use a Hugging Face Transformer model for prediction.
- Display the predicted sentiment and confidence score.
- Interact with the application through a Streamlit interface.


## Proposed Enhancements

### 1. Sentiment History

- Save every sentiment analysis performed by the user.
- Display previous analyses in a structured history table.
- Include input text, prediction, confidence score, and timestamp.


### 2. Export Results

- Allow users to export their sentiment history.
- Support CSV and TXT formats.
- Make reports easy to save and share.


### 3. Sentiment Analytics Dashboard

- Display total analyses performed.
- Show positive vs negative distribution.
- Display average confidence score.
- Visualize the results using charts.


## Project Goal

Transform the current AI sentiment analyzer into a professional dashboard capable of storing, visualizing, and exporting AI-generated insights.


## Timeline

Week 1
- Sentiment History

Week 2
- Export Functionality

Week 3
- Analytics Dashboard

## Technology Stack

### Frontend
- React
- Streamlit

### Backend
- FastAPI

### AI
- Hugging Face Transformers

### Validation
- Pydantic

### Development
- VS Code
- Git
- GitHub

## System Architecture

The following diagram illustrates the interaction between the frontend, backend, AI model, and planned extensions.

![Architecture](docs/architecture.drawio.drawio.png)


## Sprint Plan

### Sprint 1
- Sentiment History
- Store previous analyses
- History table

### Sprint 2
- Export Results
- CSV Export
- TXT Export

### Sprint 3
- Analytics Dashboard
- Charts
- Summary Statistics
- Final UI Polish

## Future AI Improvements

Currently, the application uses a pre-trained Hugging Face sentiment analysis model.

In future versions, a custom sentiment analysis model could be fine-tuned using Kaggle GPUs and integrated into the FastAPI backend to improve domain-specific accuracy.

## Project Charter

### Current Status (Sprint 1 Complete)

The application currently includes:

- React frontend
- FastAPI backend
- Hugging Face sentiment analysis model
- JSON history storage
- Loading indicator
- Input validation
- Interactive API documentation using Swagger

### Sprint 2 Goals

- Display sentiment history inside the React dashboard
- Export sentiment history as CSV
- Add visual analytics dashboard (charts and statistics)

### Sprint 3 Goals

- Improve UI/UX
- Optimize performance
- Deploy the application
- Final documentation and testing

# Product Feature Matrix

| Feature | Current Prototype | Production MVP |
|----------|-------------------|----------------|
| Sentiment Analysis | yes        | yes                 |
| Hugging Face Model | yes        | yes                 |
| History            | JSON File  | Database            |
| Authentication     | no         | Login + Signup      |
| Dashboard          | Basic      | Analytics Dashboard |
| Charts             | no         | Pie + Line Charts   |
| Export             | no         | CSV / PDF           |
| User Profiles      | no         | yes                 |
| Search             | no         | yes                 |
| Dark Mode          | no         | yes                 |
| Multiple AI Models | no         | yes                 |
| Cloud Deployment   | no         | yes                 |

# Future MVP

Phase 1

- Sentiment Analysis
- History
- Streamlit
- React

Phase 2

- Login
- Dashboard
- Charts
- CSV Export

Phase 3

- Database
- Multiple AI Models
- User Profiles
- Deployment

## Failure Handling

The application includes:

- Input validation
- Loading indicators
- Backend timeout handling
- Retry button
- Friendly error messages

## Automated Validation

The project uses:

- Pydantic response models
- pytest API tests
- GitHub Actions CI
- ESLint

This ensures that API contract violations are detected before merging changes.

## Environment Variables

Create a `.env` file inside the `frontend` folder:

```text
VITE_API_URL=http://127.0.0.1:8000
```

The frontend uses this variable to connect to the FastAPI backend.