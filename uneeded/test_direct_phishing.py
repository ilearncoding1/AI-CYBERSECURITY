"""
Test your trained phishing model directly with a specific email message.
Ensures preprocessing is identical to training.
"""
import joblib
import string

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = text.strip()
    return text

# Load model and vectorizer
model = joblib.load('phishing_model.joblib')
vectorizer = joblib.load('vectorizer.joblib')

def predict_phishing(message):
    message = clean_text(message)
    message_vector = vectorizer.transform([message])
    prediction = model.predict(message_vector)
    return "⚠️ Phishing detected" if prediction[0] == 1 else "✅ Safe message"

# Test your phishing email
phishing_email = """Dear user,

We have detected unusual activity in your account. Please verify your information immediately to avoid suspension.

Click here to verify: http://paypal-secure-login.verify-account.com

If you do not respond within 24 hours, your account will be permanently locked.

Thank you,
Security Team"""

print("Test email prediction:")
print(predict_phishing(phishing_email))
