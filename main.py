import random
import streamlit as st

st.title("The Awesome Number Generator")
st.write("Click the button below to generate a random number between 1 and 10.")

if st.button("Generate Number"):
  number = random.randint(1, 10)
  st.success(f"Your awesome number is: {number}")