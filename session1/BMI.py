import streamlit as st

# Step 1: Title
st.title("💪 BMI Calculator")
st.write("Find out your Body Mass Index in seconds.")

# Step 2: Inputs
name = st.text_input("Your name")
col1, col2 = st.columns(2)
height_cm = col1.number_input("Height (cm)", min_value=100, max_value=250, value=170)
weight_kg = col2.number_input("Weight (kg)", min_value=20, max_value=200, value=65)

# Step 3: Button + formula
if st.button("Calculate my BMI"):
    bmi = weight_kg / (height_cm / 100) ** 2
    st.write(f"{name}, your BMI is {bmi:.1f}")