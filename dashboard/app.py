import streamlit as st
import requests
import pandas as pd
import time

st.set_page_config(page_title="Fraud Ring Dashboard", layout="wide")
st.title("Real-Time Fraud Ring Monitoring")

ML_API_URL = "http://localhost:8000/score"
