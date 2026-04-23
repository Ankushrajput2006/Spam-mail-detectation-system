#!/bin/bash
# Email Classification System - Setup Script for Linux/Mac

echo ""
echo "============================================"
echo "  Email Classification System - Setup"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.7+ from https://www.python.org/"
    exit 1
fi

echo "[1/4] Python found:"
python3 --version
echo ""

# Install backend dependencies
echo "[2/4] Installing backend dependencies..."
cd backend
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully!"
echo ""

# Train the model
echo "[3/4] Training the model..."
echo "This may take a moment..."
python3 train_model.py
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to train model"
    exit 1
fi
echo "Model trained successfully!"
echo ""

# Start the API server
echo "[4/4] Starting the API server..."
echo ""
echo "============================================"
echo "  API Server is starting..."
echo "  URL: http://127.0.0.1:5000"
echo "============================================"
echo ""
echo "Keep this window open!"
echo "Open the frontend in your browser:"
echo ""
echo "Option A: Open frontend/index.html"
echo "Option B: Run in frontend folder:"
echo "         python3 -m http.server 8000"
echo "         Then go to http://localhost:8000"
echo ""
echo "============================================"
echo ""

python3 app.py
