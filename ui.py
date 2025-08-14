import streamlit as st
from backend.api import ask_model
from backend.calculations import calculate_savings, estimate_tax

def run_ui():
    st.title("💰 Personal Finance Chatbot")

    user_input = st.text_input("Ask about savings, taxes, or investments:")

    if st.button("Ask"):
        if user_input.strip():
            answer = ask_model(user_input)
            st.markdown(f"**Chatbot:** {answer}")
        else:
            st.warning("Please enter a question.")

    st.subheader("Quick Calculators")
    income = st.number_input("Monthly Income", value=0)
    expenses = st.number_input("Monthly Expenses", value=0)

    if st.button("Calculate Savings"):
        savings = calculate_savings(income, expenses)
        st.success(f"Your monthly savings: ₹{savings}")

    annual_income = st.number_input("Annual Income for Tax", value=0)
    if st.button("Estimate Tax"):
        tax = estimate_tax(annual_income)
        st.success(f"Estimated tax: ₹{tax}")