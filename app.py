
import streamlit as st

st.set_page_config(
    page_title="Chisom Calculator",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Chisom Calculator")
st.write("A simple calculator built with Python and Streamlit.")

st.divider()

st.subheader("Enter Your Numbers")

num1 = st.number_input(
    "First Number",
    value=0.0,
    key="number1"
)

num2 = st.number_input(
    "Second Number",
    value=0.0,
    key="number2"
)

operation = st.selectbox(
    "Choose Operation",
    ["Addition (+)", "Subtraction (-)", 
     "Multiplication (*)", "Division (/)"]
)

if st.button("Calculate", type="primary", use_container_width=True):

    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (*)":
        result = num1 * num2

    elif operation == "Division (/)":
        if num2 == 0:
            st.error("Cannot divide by zero.")
            st.stop()
        result = num1 / num2

    st.success(f"Result: {result:,.4f}")

    st.balloons()

st.divider()

st.caption("Developed by Chisom | Python & Streamlit")
