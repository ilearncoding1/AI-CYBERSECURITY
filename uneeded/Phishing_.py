
# -----------------------------------
# AI for Phishing Email Detection Demo
# -----------------------------------
# This script demonstrates how AI/ML can be used in cybersecurity to detect phishing emails.
# It loads a dataset, preprocesses text, trains a model, and evaluates predictions.

import pandas as pd
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# -----------------------------------
# 1. Load real dataset (CSV)
# -----------------------------------


# Load the dataset and fix columns
chemin_base = r"C:\Users\Dell\Downloads\AI CYBERSECURITY\phishing_dataset.csv.csv"
df = pd.read_csv(chemin_base, header=None)
df = df[[0]]
df.columns = ['label_text']
df[['label', 'text']] = df['label_text'].str.split(',', n=1, expand=True)
df = df[1:]  # Drop the header row
df['label'] = df['label'].map({'spam': 1, 'ham': 0})

# -----------------------------------
# Basic text preprocessing
# -----------------------------------
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = text.strip()
    return text

df['text'] = df['text'].apply(clean_text)

# -----------------------------------
# 2. Text preprocessing (TF-IDF)
# -----------------------------------
X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2)
)

X_vectorized = vectorizer.fit_transform(X)

# -----------------------------------
# 3. Train / Test split
# -----------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized, y, test_size=0.25, random_state=42
)

# -----------------------------------
# 4. Train the model
# -----------------------------------
model = MultinomialNB()
model.fit(X_train, y_train)

import joblib
joblib.dump(model, 'phishing_model.joblib')
joblib.dump(vectorizer, 'vectorizer.joblib')

# -----------------------------------
# 5. Evaluate the model
# -----------------------------------
y_pred = model.predict(X_test)


print("Model Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# -----------------------------------
# 6. Prediction function
# -----------------------------------
def predict_phishing(message):
    message_vector = vectorizer.transform([message])
    prediction = model.predict(message_vector)

    if prediction[0] == 1:
        return "⚠️ Phishing detected"
    else:
        return "✅ Safe message"

# -----------------------------------
# 7. Test with new emails (examples)
# -----------------------------------
examples = [
    "Your account is blocked click here to verify",
    "Meeting scheduled tomorrow at 10am",
    "Congratulations! You have won a free iPhone, click to claim",
    "Please review the attached invoice for your records",
    "Reset your password now to secure your account"
]
for test_email in examples:
    print(f"\nTest Email: {test_email}")
    print("Result:", predict_phishing(test_email))
