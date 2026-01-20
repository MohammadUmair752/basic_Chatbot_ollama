import streamlit as st
import ollama

st.title("Local AI Chatbot (Ollama)")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

prompt = st.chat_input("Ask something...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    response = ollama.chat(
        model="gemma3:1b",
        messages=st.session_state.messages
    )

    reply = response["message"]["content"]
    st.chat_message("assistant").markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
