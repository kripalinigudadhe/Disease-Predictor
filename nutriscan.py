import streamlit as st
import requests
import pytesseract
from PIL import Image

# Groq AI API Key
GROQ_API_KEY = "your_groq_api_key_here"


def analyze_ingredients(ingredients, disease):
    """Uses Groq AI API for nutrition guidance based on disease and ingredients."""
    prompt = f"I have {disease}. Based on these ingredients: {ingredients}, what should I avoid or include in my diet?"

    response = requests.post(
        "https://api.groq.com/v1/chat/completions",
        json={"model": "groq-llama3", "messages": [{"role": "user", "content": prompt}]},
        headers={"Authorization": f"Bearer {GROQ_API_KEY}"}
    )

    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    return "Error fetching nutrition guidance."


def app():
    st.title("🥗 NutriScan: Ingredient Analysis")
    st.write("Upload an image of product ingredients to get nutrition advice based on your disease.")

    uploaded_file = st.file_uploader("Upload an ingredients image", type=["jpg", "png", "jpeg"])

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        # Extract text from image using Tesseract
        ingredients_text = pytesseract.image_to_string(image)

        # Show extracted text
        st.write("**Extracted Ingredients:**")
        st.info(ingredients_text)

        # Get predicted disease from previous session
        disease = st.session_state.get("predicted_disease", "Unknown Disease")
        st.write(f"**Detected Disease:** {disease}")

        # Get nutrition advice
        if st.button("Get Nutrition Advice"):
            advice = analyze_ingredients(ingredients_text, disease)
            st.success("🍏 **Nutrition Guidance:**")
            st.write(advice)
