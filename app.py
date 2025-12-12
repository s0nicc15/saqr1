import streamlit as st

st.set_page_config(page_title="Saqr Project", layout="centered")

st.title("🦅 Saqr Project")
st.subheader("Government Document Verification System")

st.write("""
Saqr is a unified digital verification system that connects government entities 
to verify official documents, detect duplicates, and confirm document existence.
""")

uploaded_file = st.file_uploader("Upload an official document", type=["pdf", "png", "jpg"])

if uploaded_file:
    st.success("Document uploaded successfully")
    st.info("Status: Verification in progress (Demo)")

