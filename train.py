
import pandas as pd
import joblib
import os
import yaml

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

with open("params.yaml", "r") as f:
    params = yaml.safe_load(f)

test_size = params["train"]["test_size"]
random_state = params["train"]["random_state"]
# Load dataset
df = pd.read_excel("default of credit card clients.xls", header=1)

# Remove ID column if present
df = df.drop(columns=["ID"], errors="ignore")

# Remove missing values
df = df.dropna()

# Separate features and target
X = df.drop(columns=["Y"])
y = df["Y"].astype(int)

# Save feature names
feature_names = X.columns.tolist()

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=test_size,
    random_state=random_state,
    stratify=y
)

# Create model
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

# Save trained model
os.makedirs("models", exist_ok=True)

artifact = {
    "model": model,
    "features": feature_names
}

joblib.dump(artifact, "models/loan_default_model.joblib")

print("Model saved successfully!")
