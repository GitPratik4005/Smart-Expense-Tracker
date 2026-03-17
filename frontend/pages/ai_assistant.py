import streamlit as st
from api_client import ask_ai
from services.data_service import fetch_insights
from components.layouts import page_header


def show_ai_assistant():

    page_header(
        "🤖 AI Financial Assistant",
        "Ask questions about your spending"
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if st.button("Generate Insights"):

        with st.spinner("Analyzing your expenses..."):

            insights = fetch_insights()

            if "insights" in insights:
                st.success(insights["insights"])
            else:
                st.error(insights)

    st.divider()


    st.subheader("Ask AI About Your Finances")

    st.caption("Try asking:")

    st.write("• Where am I spending the most?")
    st.write("• How can I reduce my expenses?")
    st.write("• Which category has the highest spending?")

    question = st.text_input("Type your question")

    col1, col2 = st.columns([3, 1])

    ask = col1.button("Ask AI")
    clear = col2.button("Clear Chat")

    if clear:
        st.session_state.chat_history = []
        st.rerun()

    if ask:

        if not question.strip():
            st.warning("Please enter a question.")
            return

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            placeholder = st.empty()
            full_answer = ""

            for token in ask_ai(question):

                full_answer += token
                placeholder.markdown(full_answer)

        st.session_state.chat_history.append(
            {
            "user": question,
            "ai": full_answer
            }
        )

        st.rerun()

    st.divider()



    for chat in st.session_state.chat_history:

        with st.chat_message("user"):
            st.markdown(chat["user"])

        with st.chat_message("assistant"):
            st.markdown(chat["ai"])