
import streamlit as st
import requests

st.title("Loan Default Prediction")
st.write("Enter customer details to predict loan default risk.")

api_url = st.text_input(
    "FastAPI URL",
    value="http://127.0.0.1:8000"
)

st.subheader("Customer Details")

customer_data = {}

for i in range(1, 24):
    customer_data[f"X{i}"] = st.number_input(
        f"X{i}",
        value=0.0
    )

if st.button("Predict"):
    try:
        response = requests.post(
            f"{api_url}/predict",
            json=customer_data
        )

        if response.status_code == 200:
            result = response.json()

            st.success(f"Result: {result['result']}")
            st.write("Default Probability:",
                     result["default_probability"])
            st.write("Risk Band:", result["risk_band"])

        else:
            st.error(response.text)

    except Exception as e:
        st.error(f"API Error: {e}")
