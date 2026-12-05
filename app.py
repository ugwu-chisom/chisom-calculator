import streamlit as st

st.set_page_config(
    page_title="Chisom Calculator",
    page_icon="🧮"
)

st.title("🧮 Chisom Calculator")
st.write("A simple calculator built with Python and Streamlit.")

operation = st.selectbox(
    "Select operation",
    ["Addition (+)", "Subtraction (-)",
     "Multiplication (*)", "Division (/ )"]
)

num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

if st.button("Calculate"):
    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (*)":
        result = num1 * num2

    elif operation == "Division (/ )":
        if num2 == 0:
            st.error("Cannot divide by zero!")
            st.stop()
        result = num1 / num2

    st.success(f"Result: {result}")
