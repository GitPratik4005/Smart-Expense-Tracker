import streamlit as st
from components.style import apply_style

st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide"
)

apply_style()

with st.sidebar:

    st.markdown("💰 Expense AI")

    st.caption("Smart expense management with AI insights")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Add Expense",
            "Expenses",
            "AI Assistant"
        ]
    )

if page == "Dashboard":
    from pages.dashboard import show_dashboard
    show_dashboard()

elif page == "Add Expense":
    from pages.add_expense import show_add_expense
    show_add_expense()

elif page == "Expenses":
    from pages.expenses import show_expenses
    show_expenses()

elif page == "AI Assistant":
    from pages.ai_assistant import show_ai_assistant
    show_ai_assistant()