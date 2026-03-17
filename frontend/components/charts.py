import plotly.express as px
import pandas as pd

def category_chart(df):
    category_sum = (
        df.groupby("category")["amount"]
        .sum()
        .reset_index()
        )

    fig = px.pie(
        category_sum,
        values="amount",
        names="category",
        hole=0.5,
        title="Spending by Category"
        )
    
    return fig

def daily_chart(df):

    df["date"] = pd.to_datetime(df["date"])

    daily = (
        df.groupby("date")["amount"]
        .sum()
        .reset_index()
    )
    
    daily = daily.sort_values("date")

    fig = px.line(
        daily,
        x="date",
        y="amount",
        title="Daily Spending"
    )
    
    return fig