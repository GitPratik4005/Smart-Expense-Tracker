import streamlit as st

from utils import to_dataframe
from services.data_service import fetch_expenses
from components.layouts import page_header
from components.charts import category_chart, daily_chart
from components.metrics import show_metrics

def show_dashboard():
    
    page_header(
        "📊 Dashboard",
        "Overview of your financial activity"
    )

    #with st.spinner("Fetching expense data..."):
    expenses = fetch_expenses()


    df = to_dataframe(expenses)

    
    if df.empty:
        st.info("No expenses recorded yet. Add your first expense!")
        return
    

    #df["date"] = pd.to_datetime(df["date"])
    
    

    total = df["amount"].sum()
    avg = df["amount"].mean()
    count = len(df)

    top_category=(
        df.groupby("category")["amount"]
        .sum()
        .idxmax()
    )

    show_metrics(total,avg,count,top_category)

    st.divider()

    col1,col2 = st.columns(2)

    with col1:
        fig1 = category_chart(df)
        st.plotly_chart(fig1,width='stretch')

    with col2:
        fig2 = daily_chart(df)
        st.plotly_chart(fig2, width='stretch')

        