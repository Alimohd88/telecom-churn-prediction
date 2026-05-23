import streamlit as st
import requests

st.set_page_config(page_title="Telecom Churn Predictor", layout="centered")

st.title("📞 Telecom Churn Prediction")
st.write("Enter customer details to predict churn")

# --- Input fields ---
age = st.number_input("Age", min_value=18, max_value=100, value=35)
income = st.number_input("Income", min_value=0, value=50000)
ed = st.selectbox("Education Level", [1, 2, 3, 4, 5])
employ = st.number_input("Years Employed", min_value=0, value=10)
equip = st.selectbox("Has Equipment?", [0, 1])
callcard = st.selectbox("Uses Call Card?", [0, 1])
wireless = st.selectbox("Wireless User?", [0, 1])
tenure = st.number_input("Tenure (months)", min_value=0, value=12)
tollmon = st.number_input("Toll Monthly Charges", min_value=0.0, value=30.0)
longmon = st.number_input("Long Distance Monthly Charges", min_value=0.0, value=20.0)
TotalCharges = st.number_input("Total Charges", min_value=0.0, value=800.0)

# --- API call ---
if st.button("🔮 Predict Churn"):
    payload = {
        "age": age,
        "income": income,
        "ed": ed,
        "employ": employ,
        "equip": equip,
        "callcard": callcard,
        "wireless": wireless,
        "tenure": tenure,
        "tollmon": tollmon,
        "longmon": longmon,
        "TotalCharges": TotalCharges
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        if response.status_code == 200:
            result = response.json()["prediction"]
            if result == "Churn":
                st.error("❌ Customer is likely to CHURN")
            else:
                st.success("✅ Customer is NOT likely to churn")
        else:
            st.warning("⚠️ API error")

    except Exception as e:
        st.error(f"Connection error: {e}")
