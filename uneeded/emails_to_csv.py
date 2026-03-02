"""
Script to convert SpamAssassin email files to a CSV for phishing model training.
Assumes you have two folders in your project directory:
- spam/ (phishing/spam emails)
- easy_ham/ (legitimate emails)
"""
import os
import email
import pandas as pd

# Set these to your actual folder names if different
SPAM_DIR = 'spam'
HAM_DIR = 'easy_ham'

rows = []

def extract_body(filepath):
    with open(filepath, 'r', encoding='latin1') as f:
        msg = email.message_from_file(f)
        body = ''
        if msg.is_multipart():
            for part in msg.walk():
                ctype = part.get_content_type()
                cdispo = str(part.get('Content-Disposition'))
                if ctype == 'text/plain' and 'attachment' not in cdispo:
                    try:
                        body += part.get_payload(decode=True).decode('utf-8', errors='ignore')
                    except:
                        continue
        else:
            try:
                body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
            except:
                body = str(msg.get_payload())
        return body

# Process spam emails
for fname in os.listdir(SPAM_DIR):
    fpath = os.path.join(SPAM_DIR, fname)
    if os.path.isfile(fpath):
        body = extract_body(fpath)
        rows.append({'label': 'spam', 'text': body})

# Process ham emails
for fname in os.listdir(HAM_DIR):
    fpath = os.path.join(HAM_DIR, fname)
    if os.path.isfile(fpath):
        body = extract_body(fpath)
        rows.append({'label': 'ham', 'text': body})

# Save to CSV
out_df = pd.DataFrame(rows)
out_df.to_csv('emails_dataset.csv', index=False)
print('emails_dataset.csv created with', len(rows), 'emails.')
