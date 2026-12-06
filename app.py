
import streamlit as st

st.title("Medical Insurance Cost Prediction")

st.write("Enter your information below.")

age = st.slider("Age", 18, 100, 25)

bmi = st.number_input("BMI", 10.0, 60.0, 25.0)

children = st.selectbox("Children", [0, 1, 2, 3, 4, 5])

smoker = st.selectbox("Smoker", ["Yes", "No"])

region = st.selectbox(
    "Region",
    ["southwest", "southeast", "northwest", "northeast"]
)

if st.button("Submit"):
    st.write("Your Information:")

    st.write("Age:", age)
    st.write("BMI:", bmi)
    st.write("Children:", children)
    st.write("Smoker:", smoker)
    st.write("Region:", region)
