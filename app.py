import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict

app = FastAPI(
    title="Loan Default Prediction API",
    description="API for predicting credit card payment default",
    version="1.0"
)


saved_data = joblib.load(
    "models/loan_default_model.joblib"
)

model = saved_data["model"]
features = saved_data["features"]

class CustomerData(BaseModel):

    model_config = ConfigDict(extra="forbid")

    X1: float
    X2: float
    X3: float
    X4: float
    X5: float
    X6: float
    X7: float
    X8: float
    X9: float
    X10: float
    X11: float
    X12: float
    X13: float
    X14: float
    X15: float
    X16: float
    X17: float
    X18: float
    X19: float
    X20: float
    X21: float
    X22: float
    X23: float

@app.get("/health")
def health():
    logger.info("Health check endpoint accessed")

    return {
        "status": "healthy",
        "message": "Loan Default API is running"
    }

@app.post("/predict")
def predict(data: CustomerData):
     logger.info("Prediction request received")
    input_data = data.model_dump()

    input_df = pd.DataFrame(
        [[input_data[col] for col in features]],
        columns=features
    )

    prediction = int(model.predict(input_df)[0])
logger.info("Prediction completed successfully")
    probability = float(
        model.predict_proba(input_df)[0][1]
    )

    if probability < 0.2:
        risk = "Low"

    elif probability < 0.5:
        risk = "Medium"

    else:
        risk = "High"

    return {
        "prediction": prediction,
        "result": (
            "Default"
            if prediction == 1
            else "No Default"
        ),
        "default_probability": round(probability, 4),
        "risk_band": risk
    }
@app.post("/predict_batch")
def predict_batch(customers: list[CustomerData]):

    logger.info("Batch prediction request received")

    results = []

    for customer in customers:
        input_data = customer.model_dump()

        input_df = pd.DataFrame(
            [[input_data[col] for col in features]],
            columns=features
        )

        prediction = int(model.predict(input_df)[0])
        probability = float(model.predict_proba(input_df)[0][1])

        if probability < 0.2:
            risk = "Low"
        elif probability < 0.5:
            risk = "Medium"
        else:
            risk = "High"

        results.append({
            "prediction": prediction,
            "result": "Default" if prediction == 1 else "No Default",
            "default_probability": round(probability, 4),
            "risk_band": risk
        })

    logger.info("Batch prediction completed successfully")

    return {"predictions": results}
