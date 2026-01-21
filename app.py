import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/query"

st.set_page_config(page_title="RAG Chatbot", layout="centered")
st.title("📄 Local RAG Chatbot")

question = st.text_input("Ask a question about your documents:")

st.caption("Type your question and press **Enter** to get the answer")

if question:
    with st.spinner("Thinking..."):
        try:
            resp = requests.post(API_URL, json={"question": question}, timeout=60)
            resp.raise_for_status()
            answer = resp.json()["answer"]
            st.subheader("Answer")
            st.write(answer)
        except Exception as e:
            st.error(f"Error: {e}")