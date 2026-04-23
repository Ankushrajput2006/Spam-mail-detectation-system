from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import numpy as np

app = Flask(__name__)
CORS(app)

# Load the trained model
MODEL_PATH = 'email_classifier_model.pkl'

if os.path.exists(MODEL_PATH):
    classifier = joblib.load(MODEL_PATH)
    print(f"Model loaded from {MODEL_PATH}")
else:
    print(f"Warning: Model not found at {MODEL_PATH}")
    print("Please run train_model.py first to train the model")
    classifier = None

@app.route('/')
def index():
    return jsonify({"message": "Email Classification API is running"})

@app.route('/api/classify', methods=['POST'])
def classify_email():
    """
    Classify an email as spam or legitimate.
    
    Expected JSON:
    {
        "email": "email content here"
    }
    
    Returns:
    {
        "email": "input email",
        "prediction": 0 or 1,
        "label": "Legitimate" or "Spam",
        "confidence": float between 0 and 1
    }
    """
    
    if classifier is None:
        return jsonify({
            "error": "Model not loaded. Please train the model first."
        }), 500
    
    try:
        data = request.get_json()
        email_text = data.get('email', '').strip()
        
        if not email_text:
            return jsonify({
                "error": "Email content is required"
            }), 400
        
        # Make prediction
        prediction = classifier.predict([email_text])[0]
        probabilities = classifier.predict_proba([email_text])[0]
        
        # Get confidence (probability of the predicted class)
        confidence = float(probabilities[prediction])
        
        # Map prediction to label
        label = "Spam" if prediction == 1 else "Legitimate"
        
        return jsonify({
            "email": email_text,
            "prediction": int(prediction),
            "label": label,
            "confidence": confidence,
            "probabilities": {
                "legitimate": float(probabilities[0]),
                "spam": float(probabilities[1])
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            "error": f"Error processing request: {str(e)}"
        }), 500

@app.route('/api/classify-batch', methods=['POST'])
def classify_batch():
    """
    Classify multiple emails at once.
    
    Expected JSON:
    {
        "emails": ["email1", "email2", ...]
    }
    
    Returns:
    {
        "results": [
            {
                "email": "...",
                "prediction": 0 or 1,
                "label": "Legitimate" or "Spam",
                "confidence": float
            },
            ...
        ]
    }
    """
    
    if classifier is None:
        return jsonify({
            "error": "Model not loaded. Please train the model first."
        }), 500
    
    try:
        data = request.get_json()
        emails = data.get('emails', [])
        
        if not emails:
            return jsonify({
                "error": "At least one email is required"
            }), 400
        
        results = []
        for email_text in emails:
            email_text = str(email_text).strip()
            
            if not email_text:
                continue
            
            prediction = classifier.predict([email_text])[0]
            probabilities = classifier.predict_proba([email_text])[0]
            confidence = float(probabilities[prediction])
            label = "Spam" if prediction == 1 else "Legitimate"
            
            results.append({
                "email": email_text,
                "prediction": int(prediction),
                "label": label,
                "confidence": confidence
            })
        
        return jsonify({
            "results": results,
            "total": len(results)
        }), 200
    
    except Exception as e:
        return jsonify({
            "error": f"Error processing request: {str(e)}"
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    model_status = "loaded" if classifier is not None else "not loaded"
    return jsonify({
        "status": "healthy",
        "model": model_status
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
