import streamlit as st
from api_client import (
    get_expenses,
    get_total_spending,
    get_category_spending,
    get_ai_insights
)


@st.cache_data(ttl=60)
def fetch_expenses():
    return get_expenses()


@st.cache_data(ttl=60)
def fetch_total():
    return get_total_spending()


@st.cache_data(ttl=60)
def fetch_category():
    return get_category_spending()


@st.cache_data(ttl=60)
def fetch_insights():
    return get_ai_insights()