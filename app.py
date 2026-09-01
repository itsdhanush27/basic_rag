"""build streamlit app for the hr assistant."""

from hr_assistant.pipeline import build_hr_agent, ask
import streamlit as st

st.set_page_config(page_title="HR Assistant", page_icon=":🤖")
st.title("🤖HR Assistant")
st.caption("Ask questions about your company's HR policies and procedures.")

@st.cache_resource(show_spinner="setting up the HR assistant...")
def get_agent():
    return build_hr_agent()

agent = get_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []


#show the past conversation

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#get a new question from the user

question = st.chat_input("Ask a question about HR policies and procedures...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = ask(agent, question)
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})