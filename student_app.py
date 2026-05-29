import streamlit as st
import pickle
import numpy as np

with open("student_performance_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Student Performance Prediction")
st.write("Enter student details to predict Performance Index")

hours = st.number_input("Hours Studied", min_value=0, max_value=24)
previous_score = st.number_input("Previous Scores", min_value=0, max_value=100)
activity = st.selectbox("Extracurricular Activities", ["No", "Yes"])
sleep = st.number_input("Sleep Hours", min_value=0, max_value=24)
papers = st.number_input("Sample Question Papers Practiced", min_value=0, max_value=20)

activity_encoded = 1 if activity == "Yes" else 0

if st.button("Predict Performance"):
    input_data = np.array([[hours, previous_score, activity_encoded, sleep, papers]])
    prediction = model.predict(input_data)

    st.success(f"Predicted Performance Index: {prediction[0]:.2f}")
    
#py -3.13 -m streamlit run student_app.py 