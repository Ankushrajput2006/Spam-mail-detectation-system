@echo off
REM Email Classification System - Setup Script for Windows
REM This script sets up and runs the entire system

echo.
echo ============================================
echo   Email Classification System - Setup
echo ============================================
echo.

REM Check if Python is installed
python --version > nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Python found: 
python --version
echo.

REM Install backend dependencies
echo [2/4] Installing backend dependencies...
cd backend
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

REM Train the model
echo [3/4] Training the model...
echo This may take a moment...
python train_model.py
if errorlevel 1 (
    echo ERROR: Failed to train model
    pause
    exit /b 1
)
echo Model trained successfully!
echo.

REM Start the API server
echo [4/4] Starting the API server...
echo.
echo ============================================
echo   API Server is starting...
echo   URL: http://127.0.0.1:5000
echo ============================================
echo.
echo Keep this window open!
echo Open the frontend in your browser:
echo.
echo Option A: Double-click frontend/index.html
echo Option B: Run in frontend folder:
echo           python -m http.server 8000
echo           Then go to http://localhost:8000
echo.
echo ============================================
echo.

python app.py
