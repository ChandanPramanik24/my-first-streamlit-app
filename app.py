import streamlit as st

st.title("👋 My First Streamlit App")

name = st.text_input("Enter your name:")

if name:
    st.write(f"Hello, {name}! 👋 Welcome to Streamlit.")

age = st.slider("Select your age:", 1, 100, 25)
st.write(f"You are {age} years old.")

if st.button("Click Me"):
    st.success("🎉 You clicked the button!")
