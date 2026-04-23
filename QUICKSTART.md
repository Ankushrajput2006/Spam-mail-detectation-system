# Quick Start Guide - Email Classification System

Follow these steps to get the system running in 5 minutes!

## Step 1: Install Dependencies (1 minute)

Open Command Prompt in the `backend` folder and run:

```bash
pip install -r requirements.txt
```

## Step 2: Train the Model (1 minute)

Still in the `backend` folder, run:

```bash
python train_model.py
```

Wait for it to complete. You should see model performance metrics.

## Step 3: Start the API Server (30 seconds)

Keep the terminal open and run:

```bash
python app.py
```

You should see: `Running on http://127.0.0.1:5000`

**Keep this terminal open while using the application!**

## Step 4: Open the Frontend (30 seconds)

In a new window, navigate to the `frontend` folder and:

**Option 1 (Easiest):**
- Double-click `index.html`

**Option 2 (Better experience):**
- Open Command Prompt in `frontend` folder
- Run: `python -m http.server 8000`
- Open: http://localhost:8000

## Step 5: Test the System (2 minutes)

1. Copy this spam email:
   ```
   Get 50% off today! Limited time offer. Click here now!
   ```

2. Paste it in the text area

3. Click "Classify Email"

4. Should show: **🚫 Spam** with high confidence

5. Try a legitimate email:
   ```
   Please find the attached quarterly report for review
   ```

6. Should show: **✅ Legitimate**

## 🎉 Done!

Your email classification system is now running!

### Available Features:

- **Single Email**: Classify one email at a time
- **Batch**: Classify multiple emails (separate with `---`)
- **Examples**: Click "Load" on sample emails to test
- **Confidence Scores**: See how confident the model is
- **Probability Breakdown**: View spam vs legitimate percentages

## 📌 Important Notes

- Keep the backend terminal running while using the app
- The status indicator shows if API is connected
- The model is pre-trained on 40 sample emails
- To improve accuracy, add more training data to `train_model.py`

## ❓ Need Help?

If you get an error:

1. **"API Not Available"** → Make sure `python app.py` is running
2. **"Model not found"** → Run `python train_model.py`
3. **Port error** → Change port in `app.py` and `script.js`

See the main README.md for detailed troubleshooting!

Happy classifying! 📧✨
