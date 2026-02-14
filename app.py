import streamlit as st
import joblib
import pandas as pd

model = joblib.load("models/rf_model_latest.pkl")

st.title("Rossmann Sales Prediction")

customers = st.number_input("Customers", 0)
promo = st.selectbox("Promo", [0,1])

if st.button("Predict"):
    data = pd.DataFrame([[customers, promo, 1, 0, 2024, 5, 1, 20]],
        columns=["Customers","Promo","Open","IsWeekend","Year","Month","Day","WeekOfYear"])
    pred = model.predict(data)
    st.success(f"Predicted Sales: {pred[0]:.2f}")
