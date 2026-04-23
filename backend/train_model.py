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

# Sample email dataset
emails = [
    "Get 50% off today! Limited time offer. Click here now!",
    "Please find the attached quarterly report for review",
    "You've won a free iPhone! Claim your prize today",
    "Meeting tomorrow at 10 AM in conference room B",
    "Urgent action required! Update your account immediately",
    "Team lunch tomorrow at noon. RSVP by EOD today",
    "Congratulations! You're selected to win $1000",
    "Here are the updated project timelines",
    "Flash sale - 80% off everything today only!",
    "Can we reschedule our meeting to next week?",
    "VERIFY YOUR ACCOUNT NOW OR IT WILL BE CLOSED",
    "Review the design mockups in the shared folder",
    "You have inherited money from a distant relative",
    "Daily standup at 9 AM with development team",
    "CLICK HERE TO CLAIM YOUR FREE MONEY",
    "The project deadline has been extended to June 15",
    "You must act now or lose this opportunity!",
    "Coffee break at 3 PM in the break room",
    "Claim your exclusive VIP membership now",
    "Here's the feedback on your presentation",
    "Limited spots available - Register now!",
    "The presentation slides are ready for review",
    "Urgent: Immediate action needed on your account",
    "Great work on the latest feature implementation!",
    "Don't miss this amazing deal - 90% off",
    "Sprint review scheduled for Friday at 2 PM",
    "Your account has been compromised - Login immediately",
    "New office policy regarding work from home",
    "This is your last chance to save big",
    "Bug fixes deployed to production",
    "ACT NOW - OFFER EXPIRES TODAY",
    "Please provide feedback on the latest update",
    "Congratulations, you have won a vacation package",
    "Code review request for the authentication module",
    "Buy now, pay later with 0% interest",
    "Weekly standup notes are attached",
    "Your Amazon account has suspicious activity",
    "The new feature is live on the staging server",
    "Limited time: Buy 1 Get 1 Free",
    "Thanks for the great collaboration on this project",
]

labels = [
    1, 0, 1, 0, 1, 0, 1, 0, 1, 0,  # First 10
    1, 0, 1, 0, 1, 0, 1, 0, 1, 0,  # Second 10
    1, 0, 1, 0, 1, 0, 1, 0, 1, 0,  # Third 10
    1, 0, 1, 0, 1, 0, 1, 0, 1, 0,  # Fourth 10
]

# 1 = Spam, 0 = Legitimate

# Create DataFrame
df = pd.DataFrame({'email': emails, 'label': labels})

print("Dataset created with", len(df), "emails")
print("\nDataset distribution:")
print(df['label'].value_counts())

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    df['email'], df['label'], test_size=0.2, random_state=42
)

# Create a pipeline with TF-IDF vectorizer and Logistic Regression
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(
        max_features=1000,
        stop_words='english',
        ngram_range=(1, 2),
        min_df=1,
        max_df=0.8
    )),
    ('classifier', LogisticRegression(max_iter=200, random_state=42))
])

# Train the model
print("\nTraining the model...")
pipeline.fit(X_train, y_train)

# Make predictions
y_pred = pipeline.predict(X_test)
y_pred_proba = pipeline.predict_proba(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print("\nModel Performance:")
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-Score:  {f1:.4f}")

# Save the model
joblib.dump(pipeline, 'email_classifier_model.pkl')
print("\nModel saved as 'email_classifier_model.pkl'")
