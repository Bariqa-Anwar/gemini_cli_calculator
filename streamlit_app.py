import streamlit as st
from src.calculator import calculate

st.title("Simple Calculator")

expression = st.text_input("Enter a mathematical expression", "2+2")

if st.button("Calculate"):
    try:
        result = calculate(expression)
        st.success(f"Result: {result}")
    except ValueError as e:
        st.error(f"Error: {e}")
