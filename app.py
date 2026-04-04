import streamlit as st
import joblib
import numpy as np

model = joblib.load("C:\\Users\\libin_urv2w13\\Desktop\\mljourney\\project\\model.pkl")
scaler = joblib.load("C:\\Users\\libin_urv2w13\\Desktop\\mljourney\\project\\scaler.pkl")

st.title("California Housing Price Predictor")
st.write("Enter the housing details to predict the median house value.")

longitude = st.number_input("longitude")
latitude = st.number_input("latitude")
total_rooms = st.number_input("Total Rooms")
population = st.number_input("Population")
households = st.number_input("Households")
median_income = st.number_input("Median Income")
ocean = st.selectbox(
    "Ocean Proximity",
    ["<1H OCEAN", "INLAND", "NEAR BAY", "OTHER"]
)

ocean_1h = 1 if ocean == "<1H OCEAN" else 0
ocean_inland = 1 if ocean == "INLAND" else 0
ocean_nearbay = 1 if ocean == "NEAR BAY" else 0

if st.button("Predict Price"):

    features = np.array([[ 
        longitude,
        latitude,
        total_rooms,
        population,
        households,
        median_income,
        ocean_1h,
        ocean_inland,
        ocean_nearbay,
    ]])

    prediction = model.predict(scaler.transform(features))

    st.success(f"Predicted Median House Value: ${prediction[0]}")