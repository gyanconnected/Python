import streamlit as st
import pandas as pd

st.title("Streamlit Text Input")

name= st.text_input("Enter your name")

if name:
    # st.write("Your name is: ", name)
    st.write(f"Your name is: {name}")


st.slider("Select an age", 0, 100, 25)

options = ["C#", "C++", "Java", "Python"]

choice = st.selectbox("Select your favorite programming language", options)

st.write(f"You selected {choice}")

data = {
    "Name": ["Gyan", "Shubham", "Sunakshi", "Suraj", "Ankita"],
    "Age": [25, 30, 35, 40, 45],        
    "City": ["Ara", "New Delhi", "Mumbai", "Agra", "Patna"]
}

df = pd.DataFrame(data)
st.write(df)

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)
