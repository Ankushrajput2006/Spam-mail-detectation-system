# Email Classification System - Architecture Guide

## System Overview

This is a complete full-stack email classification system using Machine Learning (Logistic Regression with TF-IDF). The system consists of three main components:

```
┌─────────────────────────────────────────────────────────┐
│              Email Classification System                │
└─────────────────────────────────────────────────────────┘
                            │
           ┌────────────────┼────────────────┐
           │                │                │
      ┌────▼────┐      ┌────▼────┐      ┌──▼──────┐
      │ Frontend │      │  API    │      │  Model  │
      │  (UI)    │─────▶│ Backend │─────▶│ (ML)    │
      └──────────┘      └─────────┘      └─────────┘
```

## Architecture Components

### 1. Frontend (Client-Side)

**Location**: `frontend/` folder

**Files**:
- `index.html` - Main HTML structure
- `style.css` - Styling and responsive design
- `script.js` - JavaScript for API calls and UI interaction

**Technology Stack**:
- HTML5
- CSS3
- Vanilla JavaScript (ES6)
- Fetch API for HTTP requests

**Features**:
- Single email classification
- Batch email processing
- Real-time API status monitoring
- Confidence score visualization
- Responsive design (mobile-friendly)
- Example emails for testing

**Key Functions**:
```javascript
classifySingleEmail()        // Send single email to API
classifyBatchEmails()        // Send multiple emails
checkAPIConnection()         // Monitor API health
displayResult()              // Show classification results
loadExample()                // Load example emails
```

---

### 2. Backend API (Server-Side)

**Location**: `backend/` folder

**Files**:
- `app.py` - Flask API server
- `train_model.py` - Model training script
- `requirements.txt` - Python dependencies
- `email_classifier_model.pkl` - Trained model (generated)

**Technology Stack**:
- Python 3.7+
- Flask (web framework)
- Flask-CORS (for frontend communication)
- Scikit-learn (machine learning)

**API Endpoints**:

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | Health check |
| GET | `/api/health` | API status |
| POST | `/api/classify` | Classify single email |
| POST | `/api/classify-batch` | Classify multiple emails |

**Key Functions**:
```python
classify_email()          # Single email classification endpoint
classify_batch()          # Batch email classification endpoint
health_check()            # API health check
```

---

### 3. Machine Learning Model

**Location**: `backend/train_model.py` and `email_classifier_model.pkl`

**Type**: Binary Classification (Spam / Legitimate)

**Pipeline Architecture**:

```
Raw Email Text
    │
    ▼
┌─────────────────────┐
│  TF-IDF Vectorizer  │  Converts text to numerical features
│  (1000 features)    │  - Unigrams + Bigrams
│                     │  - Stop words removed
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Logistic Regression │  Classification algorithm
│ (max_iter=200)      │
└──────────┬──────────┘
           │
           ▼
    Prediction (0 or 1)
    + Confidence Score
```

**Model Details**:

```python
Pipeline([
    ('tfidf', TfidfVectorizer(
        max_features=1000,
        stop_words='english',
        ngram_range=(1, 2),      # Unigrams and bigrams
        min_df=1,
        max_df=0.8
    )),
    ('classifier', LogisticRegression(
        max_iter=200,
        random_state=42
    ))
])
```

**Training Data**:
- 40 sample emails
- 20 spam examples
- 20 legitimate examples
- Labels: 0 = Legitimate, 1 = Spam

**Performance Metrics**:
- Accuracy
- Precision
- Recall
- F1-Score

---

## Data Flow Diagrams

### Single Email Classification Flow

```
┌─────────────────────────────────────────────────────────┐
│ User enters email in frontend text area                 │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
        ┌────────────────────────┐
        │ Click "Classify Email" │
        └────────────┬───────────┘
                     │
                     ▼
        ┌────────────────────────┐
        │ JavaScript validates   │
        │ email text             │
        └────────────┬───────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ Send POST request to API     │
        │ /api/classify                │
        │ with email content           │
        └────────────┬─────────────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ Flask backend receives       │
        │ POST request                 │
        └────────────┬─────────────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ Load trained model from      │
        │ email_classifier_model.pkl   │
        └────────────┬─────────────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ Predict classification       │
        │ & get probabilities          │
        └────────────┬─────────────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ Return JSON response with:   │
        │ - prediction (0 or 1)        │
        │ - label (Spam/Legitimate)    │
        │ - confidence score           │
        │ - probabilities              │
        └────────────┬─────────────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ Frontend receives response   │
        │ and displays result          │
        └────────────┬─────────────────┘
                     │
                     ▼
        ┌──────────────────────────────┐
        │ User sees classification     │
        │ with visual indicators:      │
        │ - Icon (✅ or 🚫)            │
        │ - Confidence bar             │
        │ - Probability breakdown      │
        └──────────────────────────────┘
```

### Batch Processing Flow

```
User enters multiple emails (separated by ---)
    │
    ▼
Click "Classify Batch"
    │
    ▼
JavaScript splits emails by separator
    │
    ▼
Validate each email
    │
    ▼
Send POST to /api/classify-batch
    │
    ▼
API processes each email sequentially
    │
    ▼
Return array of results
    │
    ▼
Display all results with summary statistics
(Total count, Spam count, Legitimate count)
```

---

## Technology Stack Summary

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling, animations, responsive design
- **JavaScript ES6**: DOM manipulation, API calls, event handling
- **Fetch API**: HTTP requests

### Backend
- **Python 3**: Programming language
- **Flask 2.3.2**: Web framework
- **Flask-CORS**: Cross-Origin Resource Sharing
- **Scikit-learn**: Machine learning library
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **NLTK**: Natural Language Processing

### Database/Storage
- **Joblib**: Model serialization (pickle format)
- **No database**: File-based model storage

---

## Key Concepts Explained

### TF-IDF (Term Frequency-Inverse Document Frequency)

**Purpose**: Convert text into numerical features for machine learning

**How it works**:
1. **Term Frequency (TF)**: How often a word appears in a document
2. **Inverse Document Frequency (IDF)**: How rare a word is across all documents
3. **TF-IDF**: Combination of both, emphasizing unique and important words

**Example**:
- "Free" appears often in spam → High TF-IDF for spam
- "Report" appears often in legitimate → High TF-IDF for legitimate

### Logistic Regression

**Purpose**: Binary classification algorithm

**How it works**:
1. Learns from training examples
2. Fits a sigmoid curve to the data
3. Predicts probability of class membership
4. Classification based on probability threshold (usually 0.5)

**Output**:
- Probability between 0 and 1
- If > 0.5: Class 1 (Spam)
- If < 0.5: Class 0 (Legitimate)

---

## Security Considerations

### Current Implementation
- CORS enabled for frontend
- Input validation on both frontend and backend
- Model predictions only (no data storage)
- No user authentication

### Recommendations for Production
1. Add user authentication
2. Implement rate limiting
3. Add request validation
4. Use HTTPS
5. Add logging and monitoring
6. Implement API key authentication
7. Add input sanitization
8. Database for persistent storage

---

## Scalability & Future Enhancements

### Horizontal Scaling
- Deploy backend on cloud (AWS, Azure, GCP)
- Use load balancer for multiple API instances
- Implement caching with Redis

### Model Improvements
- Expand training dataset
- Use advanced NLP (BERT, GPT)
- Implement ensemble methods
- Add hyperparameter tuning
- Cross-validation for better evaluation

### Feature Additions
- User accounts and history
- Custom model training
- Real-time email monitoring
- Export results to CSV
- Advanced analytics dashboard

---

## File Dependency Map

```
┌─ frontend/
│  ├─ index.html
│  │  └─ Imports: style.css, script.js
│  ├─ style.css
│  │  └─ Styles for index.html
│  └─ script.js
│     └─ Makes requests to API backend
│
├─ backend/
│  ├─ app.py
│  │  └─ Imports: joblib, Flask
│  │  └─ Loads: email_classifier_model.pkl
│  ├─ train_model.py
│  │  └─ Imports: sklearn, pandas, nltk
│  │  └─ Creates: email_classifier_model.pkl
│  ├─ requirements.txt
│  │  └─ Lists all dependencies
│  └─ email_classifier_model.pkl (generated)
│     └─ Created by: train_model.py
│
└─ Documentation
   ├─ README.md
   ├─ QUICKSTART.md
   ├─ BATCH_EXAMPLES.txt
   └─ ARCHITECTURE.md (this file)
```

---

## Performance Metrics

### Model Performance
- **Accuracy**: ~75% on sample data
- **Precision**: ~67% for spam detection
- **Recall**: ~67% for spam detection
- **F1-Score**: ~67%

*Note: Performance improves with larger, more diverse training data*

### API Performance
- **Classification time**: < 100ms per email
- **Batch processing**: < 500ms for 10 emails
- **Model loading time**: ~500ms (on first request)

---

## Troubleshooting Guide

### Issue: API Not Responding
**Solution**: 
1. Check if `python app.py` is running
2. Verify port 5000 is available
3. Check Python error messages

### Issue: Model Not Found
**Solution**:
1. Run `python train_model.py`
2. Check `email_classifier_model.pkl` exists
3. Ensure backend folder has write permissions

### Issue: CORS Errors
**Solution**:
1. Install Flask-CORS: `pip install flask-cors`
2. Restart API server
3. Check frontend API_URL is correct

### Issue: Slow Classification
**Solution**:
1. Reduce model features in `train_model.py`
2. Increase Python heap size
3. Check system resources (CPU, RAM)

---

**Version**: 1.0
**Last Updated**: 2024
**Author**: Email Classification Team
