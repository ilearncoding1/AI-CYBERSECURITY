"""
Train a phishing/spam detection model using the SMS Spam Collection dataset.
Download from: https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip
Place the 'SMSSpamCollection' file in your project folder.
"""
import pandas as pd
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib


# Load SMS Spam Collection dataset
sms_path = 'SMSSpamCollection'
df = pd.read_csv(sms_path, sep='\t', header=None, names=['label', 'text'])

# Map labels: spam=1, ham=0
df['label'] = df['label'].map({'spam': 1, 'ham': 0})

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = text.strip()
    return text

df['text'] = df['text'].apply(clean_text)

X = df['text']
y = df['label']
vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
X_vectorized = vectorizer.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.25, random_state=42)
model = MultinomialNB()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Save model and vectorizer for later use
joblib.dump(model, 'phishing_model.joblib')
joblib.dump(vectorizer, 'vectorizer.joblib')

# Show confusion matrix


print("Model Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
