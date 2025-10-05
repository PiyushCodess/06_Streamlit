import streamlit as st
from transformers import pipeline

st.title("Chat with Memory")

generator = pipeline("text-generation", model="gpt2")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("You:")

if st.button("Send"):
    context = " ".join(st.session_state.chat_history[-5:])
    response = generator(context + " " + user_input, max_length=50)[0]["generated_text"]
    st.session_state.chat_history.append(f"You: {user_input}")
    st.session_state.chat_history.append(f"AI: {response}")

for chat in st.session_state.chat_history:
    st.write(chat)
