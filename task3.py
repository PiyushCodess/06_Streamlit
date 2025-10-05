import streamlit as st
from transformers import pipeline

st.title("Hugging Face Text Generator")

generator = pipeline("text-generation", model="gpt2")

prompt = st.text_area("Enter your prompt:")

if st.button("Generate"):
    result = generator(prompt, max_length=50, num_return_sequences=1)
    st.write("Generated Text:", result[0]["generated_text"])
