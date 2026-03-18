🧠 Disease Predictor with OCR
📌 Overview
The Disease Predictor is an intelligent web application that predicts possible diseases based on user input such as symptoms or medical data.
This project integrates Machine Learning with OCR (Optical Character Recognition) using Tesseract, allowing users to upload medical reports or images and automatically extract text for prediction.

🚀 Key Features
🧾 OCR-Based Input (Tesseract)
Extracts text from medical reports/images
Reduces manual data entry

🤖 Machine Learning Prediction
Predicts diseases based on symptoms/data
Uses trained models (.pkl files)

📊 Multiple Prediction Modules

General disease prediction
Rare disease detection

🧠 Encoders & Models
Pre-trained models for accurate results

🌐 Web Interface
Simple and interactive UI

🛠️ Tech Stack
Language: Python
ML Libraries: Scikit-learn, Pandas, NumPy
OCR Engine: Tesseract OCR
Framework: Flask (assumed from app.py)
Model Storage: Pickle (.pkl files)

⚙️ How It Works
📤 User uploads medical report/image
🔍 Tesseract OCR extracts text
🧹 Text is processed & cleaned
🤖 ML model analyzes symptoms/data
📈 System predicts possible disease
▶️ Installation & Setup

Clone the repository:
git clone https://github.com/your-username/Disease-Predictor.git
cd Disease-Predictor

Install dependencies:
pip install -r requirements.txt
Install Tesseract OCR:
Windows: Install from official installer and set path

Linux:
sudo apt install tesseract-ocr
Run the app:
python app.py
Open in browser:

http://127.0.0.1:5000/
📊 Use Cases
🏥 Assist in early disease detection
📄 Analyze medical reports automatically
🧑‍⚕️ Support healthcare professionals
📱 Reduce manual data entry errors

💡 Future Improvements
Deep Learning models (CNN/RNN)
Better OCR accuracy with preprocessing
Mobile app integration
Real-time doctor consultation
Cloud deployment (AWS/GCP)
