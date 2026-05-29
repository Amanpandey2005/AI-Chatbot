import streamlit as st
import requests

st.set_page_config(page_title="AI Chatbot")

st.title("🤖 Advanced AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
user_input = st.chat_input("Ask anything...")

if user_input:

    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Send request to FastAPI
    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": user_input}
    )

    bot_reply = response.json()["response"]

    # Store bot reply
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    # Show bot reply
    with st.chat_message("assistant"):
        st.markdown(bot_reply)