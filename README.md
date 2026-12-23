# Loan Default Prediction API

## Project Description
This project predicts whether a credit card customer
may default on their next month's payment.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- FastAPI
- Streamlit
- Docker
- Pytest

## Project Files
- app.py - FastAPI application
- ui.py - Streamlit user interface
- train.py - Model training
- Dockerfile - Docker configuration
- models/ - Trained model
- tests/ - API testing

## Run API
uvicorn app:app --reload

## Run Streamlit UI
streamlit run ui.py
## Project Screenshots

### FastAPI Documentation
![API Documentation](screenshots/api_documentation.png)

### Streamlit Prediction UI
![Streamlit UI](screenshots/streamlit_prediction.png)
## Run Tests
pytest tests/

## Build Docker Image
docker build -t loan-default-api .

## Run Docker Container
docker run -d --name loan-api -p 8000:8000 -p 8501:8501 loan-default-api

## Project Level
CORE

## Installation
Install the required packages:

pip install -r requirements.txt

## Model Evaluation
Model: Logistic Regression
Preprocessing: StandardScaler
Train-Test Split: 80:20
Random State: 42

## Additional Components

- DVC configuration (`dvc.yaml`, `params.yaml`)
- Deployment notes (`deployment_notes.md`)
- Application logging (`logs/app.log`)
- Drift check (`drift_check.py`)
- Model card (`model_card.md`)

Note: These are additional project components beyond the CORE requirements.
