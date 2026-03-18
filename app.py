import streamlit as st
from multiapp import MultiApp
import disease_prediction
import nutriscan

# App Title
st.set_page_config(page_title="AI-Based Rare Disease Diagnostic Tool", layout="wide")

# Multi-page app handler
app = MultiApp()

# Add pages
app.add_app("Disease Prediction", disease_prediction.app)
app.add_app("NutriScan (Ingredient Analysis)", nutriscan.app)

# Run the app
app.run()
