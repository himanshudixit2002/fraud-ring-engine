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
        else:
            st.sidebar.error("Error fetching score")
    except Exception as e:
        st.sidebar.error(f"Connection error: {e}")

st.write("---")
st.write("### Instructions")
st.markdown("""
1. Run the `simulator/generate_data.py` script to pump transactions into Kafka.
2. The Flink Stream Processor reads these, updates Redis (feature store) and Memgraph (graph db).
3. Enter a User ID from the simulator output into the sidebar to see real-time Graph Neural Network (GNN) scoring!
""")
