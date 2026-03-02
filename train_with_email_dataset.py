"""
Train a phishing email detection model using emails_dataset.csv (realistic email examples).
"""
import pandas as pd
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load the email dataset
csv_path = 'emails_dataset.csv'
df = pd.read_csv(csv_path)

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = text.strip()
    return text

df['text'] = df['text'].apply(clean_text)

X = df['text']
y = df['label'].map({'spam': 1, 'ham': 0})
vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
X_vectorized = vectorizer.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.25, random_state=42)
model = MultinomialNB()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Save model and vectorizer for use with fetch_and_test_emails.py
joblib.dump(model, 'phishing_model.joblib')
joblib.dump(vectorizer, 'vectorizer.joblib')

print("Model Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("Model and vectorizer saved. You can now test real emails.")
