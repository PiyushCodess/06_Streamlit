import streamlit as st

st.title("Hello AI App")

user_input = st.text_input("Enter your name:")

if st.button("Say Hello"):
    st.write(f"Hello {user_input}, welcome to AI world! 🚀")
