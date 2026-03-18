import streamlit as st
import joblib

# Load models
disease_model = joblib.load("disease_model.pkl")
treatment_model = joblib.load("treatment_model.pkl")
rarity_model = joblib.load("rarity_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")
disease_encoder = joblib.load("disease_encoder.pkl")
treatment_encoder = joblib.load("treatment_encoder.pkl")
rarity_encoder = joblib.load("rarity_encoder.pkl")


def app():
    st.title("🔍 Disease Prediction")
    st.write("Enter symptoms below to predict the disease, treatment, and rarity.")

    user_symptoms = st.text_area("Enter symptoms (comma-separated):",
                                 placeholder="e.g., Muscle stiffness, spasms, difficulty walking")

    if st.button("Predict Disease"):
        if user_symptoms:
            symptoms_vectorized = vectorizer.transform([user_symptoms])

            disease = disease_encoder.inverse_transform(disease_model.predict(symptoms_vectorized))[0]
            treatment = treatment_encoder.inverse_transform(treatment_model.predict(symptoms_vectorized))[0]
            rarity = rarity_encoder.inverse_transform(rarity_model.predict(symptoms_vectorized))[0]

            # Display Results
            st.success(f"**Predicted Disease:** {disease}")
            st.info(f"**Recommended Treatment:** {treatment}")
            st.warning(f"**Rarity:** {rarity}")

            # Save disease name for NutriScan
            st.session_state["predicted_disease"] = disease

