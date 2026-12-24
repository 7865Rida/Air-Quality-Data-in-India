import streamlit as st
import pandas as pd
import joblib

model = joblib.load("aqi_model.pkl")

st.title("AQI Estimator")
st.write("Pollutant readings daalo aur AQI ka andaza pao.")

defaults = {"PM2.5": 60.0, "PM10": 100.0, "NO2": 30.0, "CO": 1.0, "SO2": 12.0, "O3": 35.0}
values = {name: st.number_input(name, min_value=0.0, value=v) for name, v in defaults.items()}


def category(aqi):
    # CPCB AQI bands
    for limit, label in [(50, "Good"), (100, "Satisfactory"), (200, "Moderate"),
                         (300, "Poor"), (400, "Very Poor")]:
        if aqi <= limit:
            return label
    return "Severe"


if st.button("Estimate AQI"):
    aqi = round(model.predict(pd.DataFrame([values]))[0])
    st.metric("Estimated AQI", aqi)
    st.info(f"Category: {category(aqi)}")
