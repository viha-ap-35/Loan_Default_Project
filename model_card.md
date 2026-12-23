# Model Card

## Model Name
Loan Default Prediction Model

## Project
From Notebook to Service: Packaging a Loan Default Model as an API

## Model Purpose
This model predicts whether a credit card customer may default on their next month's payment.

## Intended Use
This model is developed for educational and demonstration purposes.
It should not be used as the sole basis for real-world financial decisions.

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

## Model Performance
- Accuracy: 80.77%
- Default Class Precision: 0.69
- Default Class Recall: 0.24
- Default Class F1-score: 0.36

## Limitations
- Predictions depend on the quality of the input data.
- The model may not perform equally well for all customer groups.
- Predictions should not be the only basis for financial decisions.
- The model has relatively low recall for the default class.
- Fairness across demographic groups requires further evaluation.

## Deployment
The model is served using FastAPI and Streamlit with Docker.

## Testing
The API is tested using Pytest.
