import streamlit as st

from ai.chatbot import CohortIQBot


bot = CohortIQBot()


def show():

    st.title("🤖 Ask CohortIQ")

    st.caption("AI-powered Executive Assistant")

    question = st.text_input(
        "Ask your question",
        placeholder="Example: How many students are placed?"
    )

    if st.button("Ask"):

        if question.strip():

            with st.spinner("Thinking..."):

                answer = bot.ask(question)

            st.success(answer)