import streamlit as st
import pickle
import numpy as np

# Load model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Title
st.title("IMDb Movie Rating Predictor")

# Inputs
year = st.number_input("Year", min_value=1900, max_value=2100, step=1)
runtime = st.number_input("Runtime (Minutes)", min_value=0)
Rating = st.number_input("Rating", min_value=0)
votes = st.number_input("Votes", min_value=0)
revenue = st.number_input("Revenue (Millions)", min_value=0.0)
metascore = st.number_input("Metascore", min_value=0)

# Predict button
if st.button("Predict"):
    # Convert input to numpy array with correct shape
    data = np.array([[year, runtime,Rating,votes, revenue, metascore]], dtype=float)

    # Prediction
    result = model.predict(data)

    # Output
    st.success(f"Predicted Rating: {round(result[0], 2)}")