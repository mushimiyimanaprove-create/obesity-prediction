import numpy as np
import streamlit as st
import pickle

# Load the trained model
with open('obesity.sav', 'rb') as file:
    model = pickle.load(file)
    
# Title
st.title("obesity prediction")
st.write("Enter your details below to check your weight category:")

# --- User Inputs ---
id_ = st.number_input("ID", min_value=1, value=1, step=1)
age = st.number_input("Age", min_value=1, max_value=120, value=25)
gender = st.selectbox("Gender", ["Male", "Female"])
height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=170.0)
weight = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0, value=70.0)

# --- BMI Calculation ---
if st.button("Predict"):
    # Convert height from cm to meters
    height_m = height / 100
    
    # Compute BMI
    bmi = weight / (height_m ** 2)
    
    # Determine BMI Category
    if bmi < 18.5:
        label = "Underweight"
    elif 18.5 <= bmi < 25:
        label = "Normal Weight"
    elif 25 <= bmi < 30:
        label = "Overweight"
    else:
        label = "Obese"
    
    # --- Display Results ---
    st.success(f"Your BMI is **{bmi:.1f}**, which falls under the category: **{label}**")
    
    # Optional details
    st.write(f"**Details:**")
    st.write(f"- ID: {id_}")
    st.write(f"- Age: {age}")
    st.write(f"- Gender: {gender}")
    st.write(f"- Height: {height} cm")
    st.write(f"- Weight: {weight} kg")