import pandas as pd
import numpy as np

def calculate_psi(expected, actual, bins=10):

    expected = np.array(expected)
    actual = np.array(actual)

    breakpoints = np.linspace(
        min(expected.min(), actual.min()),
        max(expected.max(), actual.max()),
        bins + 1
    )

    expected_counts, _ = np.histogram(expected, bins=breakpoints)
    actual_counts, _ = np.histogram(actual, bins=breakpoints)

    expected_pct = expected_counts / len(expected)
    actual_pct = actual_counts / len(actual)

    expected_pct = np.where(expected_pct == 0, 0.0001, expected_pct)
    actual_pct = np.where(actual_pct == 0, 0.0001, actual_pct)

    psi = np.sum(
        (actual_pct - expected_pct) *
        np.log(actual_pct / expected_pct)
    )

    return psi


# Load training dataset
df = pd.read_excel("default of credit card clients.xls", header=1)

# Select one numeric feature
expected_data = df["AGE"].dropna()

# Simulated new customer data for demonstration
actual_data = expected_data.sample(
    n=min(1000, len(expected_data)),
    random_state=42
).to_numpy()

# Calculate PSI
psi_value = calculate_psi(expected_data, actual_data)

print("PSI Value:", round(psi_value, 4))

if psi_value < 0.1:
    print("No significant data drift")
elif psi_value < 0.2:
    print("Moderate data drift")
else:
    print("Significant data drift")
