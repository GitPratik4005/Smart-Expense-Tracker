import streamlit as st


def apply_style():

    st.markdown(
        """
        <style>

        /* page padding */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* sidebar width */
        section[data-testid="stSidebar"] {
            width: 260px;
        }

        /* metric card styling */
        div[data-testid="metric-container"] {
            background-color: rgba(250,250,250,0.03);
            padding: 15px;
            border-radius: 10px;
            border: 1px solid rgba(200,200,200,0.1);
        }

        /* chat bubble user */
        .user-bubble {
            background-color: #2c7be5;
            color: white;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 8px;
        }

        /* chat bubble ai */
        .ai-bubble {
            background-color: #f1f3f5;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 12px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )