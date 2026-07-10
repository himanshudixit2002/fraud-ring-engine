import streamlit as st
import requests
import pandas as pd
import time

st.set_page_config(page_title="Fraud Ring Dashboard", layout="wide")
st.title("Real-Time Fraud Ring Monitoring")

ML_API_URL = "http://localhost:8000/score"

# User input to check score
st.sidebar.header("Check User Fraud Score")
user_id = st.sidebar.text_input("User ID", "")

if st.sidebar.button("Check Score") and user_id:
    try:
        res = requests.post(ML_API_URL, json={"user_id": user_id})
        if res.status_code == 200:
            data = res.json()
            st.sidebar.success("Success!")
            st.write(f"### Results for User: `{user_id}`")
            prob = data['fraud_probability']
            st.metric("Fraud Probability", f"{prob:.2%}")
            
            st.write("#### Extracted Graph Features")
            features = data.get('features', {})
            st.json(features)
