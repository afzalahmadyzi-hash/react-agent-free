import streamlit as st
from agent import ask_agent

st.set_page_config(
    page_title="Free ReAct Agent",
    page_icon="🤖"
)

st.title("🤖 Free ReAct AI Agent")
st.write(
    "Ollama + LangGraph + DuckDuckGo + Wikipedia"
)

question = st.text_area(
    "Ask anything"
)

if st.button("Run Agent"):

    if question:

        with st.spinner("Thinking..."):

            try:
                answer = ask_agent(question)

                st.success("Done")

                st.write(answer)

            except Exception as e:

                st.error(str(e))