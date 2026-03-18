import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("rare_disease_data.csv").dropna()

# Extract features & labels
X = df["Symptoms"]
y_disease = df["Disease Name"]
y_treatment = df["Possible Treatments"]
y_rarity = df["Prevalence"]

# Convert symptoms text into numerical features using TF-IDF
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Encode categorical outputs
disease_encoder = LabelEncoder()
treatment_encoder = LabelEncoder()
rarity_encoder = LabelEncoder()

y_disease_encoded = disease_encoder.fit_transform(y_disease)
y_treatment_encoded = treatment_encoder.fit_transform(y_treatment)
y_rarity_encoded = rarity_encoder.fit_transform(y_rarity)

# Train-test split
X_train, X_test, y_disease_train, y_disease_test = train_test_split(X_vectorized, y_disease_encoded, test_size=0.2, random_state=42)
X_train, X_test, y_treatment_train, y_treatment_test = train_test_split(X_vectorized, y_treatment_encoded, test_size=0.2, random_state=42)
X_train, X_test, y_rarity_train, y_rarity_test = train_test_split(X_vectorized, y_rarity_encoded, test_size=0.2, random_state=42)

# Train models
disease_model = MultinomialNB().fit(X_train, y_disease_train)
treatment_model = MultinomialNB().fit(X_train, y_treatment_train)
rarity_model = MultinomialNB().fit(X_train, y_rarity_train)

# Save models and vectorizer
joblib.dump(disease_model, "disease_model.pkl")
joblib.dump(treatment_model, "treatment_model.pkl")
joblib.dump(rarity_model, "rarity_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
joblib.dump(disease_encoder, "disease_encoder.pkl")
joblib.dump(treatment_encoder, "treatment_encoder.pkl")
joblib.dump(rarity_encoder, "rarity_encoder.pkl")

print("Models trained and saved successfully.")
