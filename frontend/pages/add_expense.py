import streamlit as st
from api_client import add_expense


def show_add_expense():

    st.header("➕ Add Expense")

    with st.form("expense_form"):

        amount = st.number_input("Amount *", min_value=0.0)

        category = st.text_input("Category *")

        subcategory = st.text_input("Subcategory")

        payment_mode = st.selectbox(
            "Payment Mode *",
            ["Cash", "Card", "UPI"]
        )

        date = st.date_input("Date")

        notes = st.text_area("Notes")

        submit = st.form_submit_button("Save Expense")

        if submit:

            if amount <= 0:
                st.error("Amount must be greater than 0.")
                return

            if not category.strip():
                st.error("Category is required.")
                return

            if not payment_mode:
                st.error("Payment mode is required.")
                return

            data = {
                "amount": amount,
                "category": category,
                "subcategory": subcategory,
                "payment_mode": payment_mode,
                "date": str(date),
                "notes": notes
            }

            add_expense(data)

            st.success("Expense added successfully")

            st.cache_data.clear()

            st.rerun()