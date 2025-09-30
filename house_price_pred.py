import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load your trained Gradient Boosting model
model = joblib.load("final_gradient_boosting_model.pkl")

st.title("House Price Prediction App")

st.subheader("Enter Feature Values:")

# Create input fields for each feature
CRIM = st.number_input("CRIM (per capita crime rate)", value=0.0)
ZN = st.number_input("ZN (proportion of residential land)", value=0.0)
INDUS = st.number_input("INDUS (proportion of non-retail business acres)", value=0.0)
CHAS = st.selectbox("CHAS (Charles River dummy)", [0, 1])
NOX = st.number_input("NOX (nitric oxides concentration)", value=0.0)
RM = st.number_input("RM (average rooms per dwelling)", value=0.0)
AGE = st.number_input("AGE (proportion of owner-occupied units)", value=0.0)
DIS = st.number_input("DIS (weighted distances to employment)", value=0.0)
RAD = st.number_input("RAD (index of accessibility to highways)", value=0)
TAX = st.number_input("TAX (property tax rate per $10k)", value=0.0)
PTRATIO = st.number_input("PTRATIO (pupil-teacher ratio)", value=0.0)
B = st.number_input("B (proportion of blacks)", value=0.0)
LSTAT = st.number_input("LSTAT (% lower status population)", value=0.0)

# When user clicks the button
if st.button("Predict Price"):
    # Create a dataframe with input values
    input_data = pd.DataFrame({
        "CRIM":[CRIM],
        "ZN":[ZN],
        "INDUS":[INDUS],
        "CHAS":[CHAS],
        "NOX":[NOX],
        "RM":[RM],
        "AGE":[AGE],
        "DIS":[DIS],
        "RAD":[RAD],
        "TAX":[TAX],
        "PTRATIO":[PTRATIO],
        "B":[B],
        "LSTAT":[LSTAT]
    })
    
    # Make prediction
    prediction = model.predict(input_data)
    
    st.success(f"Predicted House Price: ${prediction[0]:,.2f}")
