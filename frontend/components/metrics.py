import streamlit as st
from utils import currency



def show_metrics(total, avg , count, top_category):
    col1,col2,col3,col4 = st.columns(4)
    with col1:
        st.metric("Total Spending",currency(total))

    with col2: 
        st.metric("Average Expnese", currency(avg))

    with col3:
        st.metric("Transactions",count)

    with col4:
        st.metric("Top Category",top_category)