import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
    nltk.download('punkt')

import kagglehub

# Download latest version
path = kagglehub.dataset_download("uciml/sms-spam-collection-dataset")

print("Path to dataset files:", path)

# Load the dataset
import os
csv_file = os.path.join(path, "spam.csv")
df = pd.read_csv(csv_file, encoding='latin-1')
df = df[['v1', 'v2']]
df.columns = ['label', 'email']
df['label'] = df['label'].map({'spam': 1, 'ham': 0})

print("Dataset created with", len(df), "emails")
print("\nDataset distribution:")
print(df['label'].value_counts())

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    df['email'], df['label'], test_size=0.2, random_state=42
)

# Try multiple models and use the best one
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import LinearSVC
from sklearn.metrics import roc_auc_score

print("\nTraining multiple models to find the best one...\n")

models = {
    'LogisticRegression (Balanced)': Pipeline([
        ('tfidf', TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 3),
            min_df=1,
            max_df=0.9
        )),
        ('classifier', LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42))
    ]),
    'RandomForest (Balanced)': Pipeline([
        ('tfidf', TfidfVectorizer(
            max_features=3000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )),
        ('classifier', RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42, n_jobs=-1))
    ]),
    'GradientBoosting': Pipeline([
        ('tfidf', TfidfVectorizer(
            max_features=3000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )),
        ('classifier', GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, random_state=42))
    ])
}

best_model = None
best_score = 0
best_name = ''
results = {}

for name, pipeline in models.items():
    print(f"Training {name}...")
    pipeline.fit(X_train, y_train)
    
    y_pred = pipeline.predict(X_test)
    y_pred_proba = pipeline.predict_proba(X_test)[:, 1]
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    
    # Use F1 score as the primary metric (balances precision and recall)
    score = f1
    
    results[name] = {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'roc_auc': roc_auc,
        'score': score
    }
    
    print(f"  Accuracy:  {accuracy:.4f}")
    print(f"  Precision: {precision:.4f}")
    print(f"  Recall:    {recall:.4f}")
    print(f"  F1-Score:  {f1:.4f}")
    print(f"  ROC-AUC:   {roc_auc:.4f}\n")
    
    if score > best_score:
        best_score = score
        best_model = pipeline
        best_name = name

print(f"\n{'='*60}")
print(f"Best Model: {best_name}")
print(f"F1-Score: {best_score:.4f}")
print(f"{'='*60}\n")

# Use the best model for final evaluation
y_pred = best_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("Best Model Final Performance:")
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-Score:  {f1:.4f}")

# Save the best model
joblib.dump(best_model, 'email_classifier_model.pkl')
print("\nModel saved as 'email_classifier_model.pkl'")

# Test the model on some examples
print("\n" + "="*60)
print("Testing model predictions on sample emails:")
print("="*60 + "\n")

test_emails = [
    ('Get 50% off today! Limited time offer. Click here now!', 1),  # Should be spam
    ('Please find the attached quarterly report for review', 0),  # Should be legitimate
    ('You have won a free iPhone! Claim your prize today', 1),  # Should be spam
    ('Meeting tomorrow at 10 AM in conference room B', 0),  # Should be legitimate
    ('Urgent: Your account needs verification. Click the link', 1),  # Should be spam
    ('Thanks for your email. I will review it tomorrow', 0),  # Should be legitimate
    ('CONGRATULATIONS! You are selected as winner', 1),  # Should be spam
    ('The project deadline has been extended to next week', 0),  # Should be legitimate
    ('FREE MONEY NOW!!! Limited time only!!!', 1),  # Should be spam
    ('Please attend the team meeting on Thursday at 2 PM', 0),  # Should be legitimate
]

correct_predictions = 0
for email_text, expected in test_emails:
    pred = best_model.predict([email_text])[0]
    proba = best_model.predict_proba([email_text])[0]
    confidence = max(proba)
    is_correct = '✓' if pred == expected else '✗'
    label = 'Spam' if pred == 1 else 'Legitimate'
    expected_label = 'Spam' if expected == 1 else 'Legitimate'
    
    if pred == expected:
        correct_predictions += 1
    
    print(f"{is_correct} Predicted: {label:11} (conf: {confidence:.3f}) | Expected: {expected_label:11}")
    print(f"   Email: {email_text[:60]}...\n")

print(f"Correct Predictions: {correct_predictions}/{len(test_emails)}")
