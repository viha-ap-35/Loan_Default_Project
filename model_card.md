# Model Card

## Model Name
Loan Default Prediction Model

## Project
From Notebook to Service: Packaging a Loan Default Model as an API

## Model Purpose
This model predicts whether a credit card customer may default on their next month's payment.

## Dataset
UCI Default of Credit Card Clients dataset.

## Algorithm
Machine Learning classification model trained using Scikit-learn.

## Input Features
The model uses 23 customer-related features (X1 to X23).

## Output
- 0 – No Default
- 1 – Default

## Risk Classification
- Low Risk – Probability below 0.20
- Medium Risk – Probability from 0.20 to below 0.50
- High Risk – Probability of 0.50 or above

## Limitations
- Predictions depend on the quality of the input data.
- The model may not perform equally well for all customer groups.
- Predictions should not be the only basis for financial decisions.

## Deployment
The model is served using FastAPI and Streamlit with Docker.

## Testing
The API is tested using Pytest.
