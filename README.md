# Email Classification System

A complete email classification system using Natural Language Processing (NLP) with Logistic Regression. This system detects spam emails with a modern web-based interface.

## 🎯 Features

- **Machine Learning Based**: Uses Logistic Regression with TF-IDF vectorization
- **Single Email Classification**: Classify one email at a time
- **Batch Processing**: Classify multiple emails in one request
- **Real-time Results**: Instant classification with confidence scores
- **Modern UI**: Clean, responsive web interface
- **API Backend**: RESTful API built with Flask
- **Probability Scores**: Get detailed probability breakdown

## 📁 Project Structure

```
ecs/
├── backend/
│   ├── requirements.txt           # Python dependencies
│   ├── train_model.py             # Model training script
│   ├── app.py                     # Flask API server
│   └── email_classifier_model.pkl # Trained model (generated)
└── frontend/
    ├── index.html                 # Main HTML file
    ├── style.css                  # Styling
    └── script.js                  # JavaScript functionality
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- pip (Python package manager)
- A web browser
- Terminal/Command Prompt

### Installation & Setup

#### 1. Set Up Backend

```bash
# Navigate to the backend folder
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Train the model (run once)
python train_model.py
```

You should see output like:
```
Dataset created with 40 emails
Model Performance:
Accuracy:  0.7500
Precision: 0.6667
Recall:    0.6667
F1-Score:  0.6667
Model saved as 'email_classifier_model.pkl'
```

#### 2. Start the API Server

```bash
# From the backend folder
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

#### 3. Open Frontend

Simply open the `frontend/index.html` file in your web browser, or serve it locally:

**Option A: Direct Opening**
- Double-click `frontend/index.html` to open in your default browser

**Option B: Using Python Simple Server**
```bash
# From the frontend folder
python -m http.server 8000
# Then open http://localhost:8000 in your browser
```

**Option C: Using VS Code**
- Install "Live Server" extension
- Right-click on `index.html` and select "Open with Live Server"

## 💡 How It Works

### Backend Architecture

**1. Model Training (train_model.py)**
- Loads sample email dataset
- Splits into training/testing sets (80/20)
- Creates a pipeline with:
  - **TF-IDF Vectorizer**: Converts text to numerical features
  - **Logistic Regression**: Classification algorithm
- Evaluates model performance
- Saves model as `email_classifier_model.pkl`

**2. API Server (app.py)**
- `/api/classify` - Classify single email
- `/api/classify-batch` - Classify multiple emails
- `/api/health` - Check API status
- CORS enabled for frontend communication

### Frontend

**Interactive Web Interface**
- Single email classification with confidence scores
- Batch email processing
- Sample emails for testing
- Real-time API status indicator
- Detailed probability breakdown
- Responsive design for mobile devices

## 🎨 Usage

### Single Email Classification

1. Open the application in your browser
2. Enter or paste email content in the text area
3. Click "Classify Email"
4. View results with confidence score and spam/legitimate label

### Batch Classification

1. Enter multiple emails separated by `---` on a new line
2. Click "Classify Batch"
3. View all results with summary statistics

### Sample Emails

Use the provided example emails to test:
- **Spam**: "Get 50% off today! Limited time offer."
- **Legitimate**: "Please find the attached quarterly report for review"

## 🔧 API Endpoints

### Single Email Classification

**POST** `/api/classify`

Request:
```json
{
    "email": "Your email content here"
}
```

Response:
```json
{
    "email": "Your email content here",
    "prediction": 1,
    "label": "Spam",
    "confidence": 0.85,
    "probabilities": {
        "legitimate": 0.15,
        "spam": 0.85
    }
}
```

### Batch Classification

**POST** `/api/classify-batch`

Request:
```json
{
    "emails": ["email1", "email2", "email3"]
}
```

Response:
```json
{
    "results": [
        {
            "email": "email1",
            "prediction": 1,
            "label": "Spam",
            "confidence": 0.85
        },
        ...
    ],
    "total": 3
}
```

### Health Check

**GET** `/api/health`

Response:
```json
{
    "status": "healthy",
    "model": "loaded"
}
```

## 📊 Model Details

### Features Used
- **TF-IDF Vectorization**
  - Maximum 1000 features
  - Unigrams and bigrams
  - English stop words removed
  - Min document frequency: 1
  - Max document frequency: 80%

### Classifier
- **Algorithm**: Logistic Regression
- **Max iterations**: 200
- **Random state**: 42 (for reproducibility)

### Training Data
- 40 sample emails
- 20 spam examples
- 20 legitimate examples
- 80/20 train-test split

## 🧪 Testing

Test with provided sample emails:

**Spam Emails:**
- "Get 50% off today! Limited time offer. Click here now!"
- "You've won a free iPhone! Claim your prize today"
- "Congratulations! You're selected to win $1000"

**Legitimate Emails:**
- "Please find the attached quarterly report for review"
- "Meeting tomorrow at 10 AM in conference room B"
- "Here are the updated project timelines"

## 🔐 Improving the Model

To improve accuracy, you can:

1. **Expand training data**: Add more emails to `train_model.py`
2. **Better features**: Adjust TF-IDF parameters
3. **Different algorithm**: Try SVM, Naive Bayes, or Random Forest
4. **Fine-tuning**: Adjust Logistic Regression hyperparameters

Example of adding more training data:

```python
emails.extend([
    "Your new email 1",
    "Your new email 2",
    ...
])
labels.extend([0, 1, ...])  # 0 = Legitimate, 1 = Spam
```

## 🐛 Troubleshooting

### "API Not Available" Error
- Make sure backend is running: `python app.py`
- Check if running on correct port: http://127.0.0.1:5000
- Check for Python errors in terminal

### Model not found
- Run `python train_model.py` first
- Check that `email_classifier_model.pkl` exists in backend folder

### CORS errors
- Make sure Flask-CORS is installed: `pip install flask-cors`
- Restart the backend server

### Port already in use
- Change port in `app.py`: `app.run(port=5001)`
- Update API_URL in `script.js`: `const API_URL = 'http://127.0.0.1:5001'`

## 📚 Dependencies

### Backend
- Flask 2.3.2 - Web framework
- Flask-CORS 4.0.0 - CORS support
- Scikit-learn 1.3.0 - ML library
- Pandas 2.0.3 - Data processing
- NumPy 1.24.3 - Numerical computing
- NLTK 3.8.1 - NLP library
- Joblib 1.3.1 - Model serialization

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript (ES6)

## 🎓 Learning Resources

- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [NLTK Documentation](https://www.nltk.org/)
- [TF-IDF Explained](https://en.wikipedia.org/wiki/Tf%E2%80%93idf)
- [Logistic Regression](https://en.wikipedia.org/wiki/Logistic_regression)

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to enhance this project by:
- Adding more training data
- Improving the frontend design
- Implementing additional features
- Optimizing the model

## ✨ Future Enhancements

- [ ] User authentication
- [ ] Email history tracking
- [ ] Custom model training
- [ ] Advanced NLP techniques (BERT, etc.)
- [ ] Database integration
- [ ] Docker containerization
- [ ] Mobile app version
- [ ] Real-time email monitoring

---

**Happy Classifying! 📧**
