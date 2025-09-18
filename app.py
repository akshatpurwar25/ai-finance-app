
import streamlit as st


def categorize(expense):
    expense = expense.lower()
    if "uber" in expense or "bus" in expense or "taxi" in expense:
        return "Transport"
    elif "mcdonald" in expense or "pizza" in expense or "burger" in expense:
        return "Food"
    elif "netflix" in expense or "spotify" in expense or "movie" in expense:
        return "Entertainment"
    else:
        return "Other"


st.title("🧠 AI Expense Categorizer")

user_input = st.text_area("Enter your expenses separated by commas (e.g. Uber, Netflix, Pizza):")

if st.button("Categorize"):
    expenses = [e.strip() for e in user_input.split(",")]
    for e in expenses:
        category = categorize(e)
        st.write(f"💸 *{e}* → 🗂 {category}")
        
        st.write("✅ Categorization complete!")