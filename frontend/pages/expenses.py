import streamlit as st
import pandas as pd

from utils import to_dataframe,currency
from services.data_service import fetch_expenses
from api_client import delete_expense
from components.layouts import page_header


def show_expenses():

    page_header(
        "📊 Dashboard",
        "Overview of your financial activity"
    )

    with st.spinner("Loading expenses..."):
        expenses = fetch_expenses()

    df = to_dataframe(expenses)

    if df.empty:
        st.info("No expenses found.")
        return
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date", ascending=False)

    st.subheader("Filters")

    col1, col2, col3 = st.columns(3)

    start_date = col1.date_input(
        "From Date",
        df["date"].min()
    )

    end_date = col2.date_input(
        "To Date",
        df["date"].max()
    )

    categories = ["All"] + sorted(df["category"].unique())

    selected_category = col3.selectbox(
        "Category",
        categories
    )

    filtered = df.copy()

    filtered = filtered[
        (filtered["date"] >= pd.to_datetime(start_date)) &
        (filtered["date"] <= pd.to_datetime(end_date))
    ]

    if selected_category != "All":
        filtered = filtered[
            filtered["category"] == selected_category
        ]

    st.divider()

    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="expenses.csv",
        mime="text/csv"
    )

    st.divider()

    header = st.columns([2,2,2,3,1])

    header[0].write("Date")
    header[1].write("Category")
    header[2].write("Amount")
    header[3].write("Notes")
    header[4].write("")

    for _,row in filtered.sort_values(
        "date",
        ascending=False
    ).iterrows():

        with st.container():

            col1, col2, col3, col4, col5 = st.columns([2,2,2,3,1])

            col1.write(row["date"])
            col2.write(row["category"])
            col3.write(currency(row["amount"]))
            col4.write(row["notes"])

            if col5.button("🗑", key=row["id"]):

                delete_expense(row["id"])

                st.success("Expense deleted")

                st.cache_data.clear()

                st.rerun()