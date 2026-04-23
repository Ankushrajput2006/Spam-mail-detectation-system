# 📧 Email Classification System - Quick Navigation

Welcome to the Email Classification System! This file helps you navigate all the files.

## 🎯 Start Here

1. **First Time?** → Read [QUICKSTART.md](QUICKSTART.md) (5 minutes)
2. **Want Details?** → Read [README.md](README.md) (comprehensive guide)
3. **Curious About Code?** → Read [ARCHITECTURE.md](ARCHITECTURE.md) (system design)
4. **Executive Summary?** → Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) (overview)

---

## 📂 File Guide

### 📚 Documentation (Read These First)

| File | Purpose | Time |
|------|---------|------|
| [QUICKSTART.md](QUICKSTART.md) | Get running in 5 minutes | 5 min |
| [README.md](README.md) | Complete documentation | 15 min |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System design & technical details | 20 min |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Project overview & features | 10 min |
| [BATCH_EXAMPLES.txt](BATCH_EXAMPLES.txt) | Sample emails for testing | 2 min |

### 💻 Backend Code (Python)

| File | Purpose |
|------|---------|
| `backend/app.py` | Flask API server - Run this to start backend |
| `backend/train_model.py` | Train the ML model - Run once before app.py |
| `backend/requirements.txt` | Python dependencies - Install first |

### 🎨 Frontend Code (Web)

| File | Purpose |
|------|---------|
| `frontend/index.html` | Main web page - Open this in browser |
| `frontend/style.css` | Styling and layout |
| `frontend/script.js` | JavaScript - handles API calls |

### 🤖 Auto-Setup Scripts

| File | Purpose |
|------|---------|
| `setup.bat` | Windows: Automatic setup & launch |
| `setup.sh` | Linux/Mac: Automatic setup & launch |

---

## 🚀 How to Run

### Fastest Way (Auto-Setup)

**Windows:**
```bash
# Double-click setup.bat
# Then open frontend/index.html in browser
```

**Linux/Mac:**
```bash
bash setup.sh
# Then open frontend/index.html in browser
```

### Manual Way

**Step 1: Install Dependencies**
```bash
cd backend
pip install -r requirements.txt
```

**Step 2: Train the Model**
```bash
python train_model.py
```

**Step 3: Start the API**
```bash
python app.py
# Keep this terminal open!
```

**Step 4: Open Frontend**
- Double-click `frontend/index.html` in file explorer
- OR run `python -m http.server 8000` and go to http://localhost:8000

---

## 📖 Documentation Map

```
Start Your Journey
    ↓
QUICKSTART.md ←─ Need to get running fast?
    ↓
    ├─→ README.md ←─ Need all the details?
    │       ↓
    │       └─→ Troubleshooting section
    │
    ├─→ ARCHITECTURE.md ←─ Want to understand the design?
    │       ↓
    │       └─→ Component descriptions, data flows
    │
    ├─→ PROJECT_SUMMARY.md ←─ Executive summary?
    │       ↓
    │       └─→ Feature list, system overview
    │
    └─→ BATCH_EXAMPLES.txt ←─ Need sample emails?
            ↓
            └─→ Pre-made test data
```

---

## 🧪 Quick Testing

### Test Email 1 (Should be Spam)
```
Get 50% off today! Limited time offer. Click here now!
```

### Test Email 2 (Should be Legitimate)
```
Please find the attached quarterly report for review
```

### More Examples
See [BATCH_EXAMPLES.txt](BATCH_EXAMPLES.txt)

---

## 🆘 Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| API not working | Make sure `python app.py` is running |
| "Model not found" | Run `python train_model.py` first |
| Frontend won't load | Double-click `frontend/index.html` directly |
| Port already in use | Change port in `app.py` and update `script.js` |

See [README.md](README.md) for detailed troubleshooting.

---

## 📊 System at a Glance

- **Type**: Full-stack ML application
- **Frontend**: HTML/CSS/JavaScript
- **Backend**: Flask (Python)
- **ML Algorithm**: Logistic Regression + TF-IDF
- **Task**: Email spam classification
- **Status**: ✅ Ready to use

---

## 🎓 What You'll Learn

By exploring this project, you'll understand:
- How to build a full-stack ML application
- How NLP works (TF-IDF vectorization)
- How to train machine learning models
- How to build a Flask API
- How to create responsive web interfaces
- How to connect frontend and backend

---

## 🔗 File Dependency Flow

```
User Opens Browser
        ↓
frontend/index.html
        ↓
    ├─ style.css (styling)
    └─ script.js (sends requests to API)
        ↓
backend/app.py (running on port 5000)
        ↓
    └─ email_classifier_model.pkl (trained model)
```

---

## 📝 Next Steps

1. ✅ Read [QUICKSTART.md](QUICKSTART.md)
2. ✅ Run `setup.bat` or `bash setup.sh`
3. ✅ Open `frontend/index.html`
4. ✅ Test with sample emails
5. ✅ Explore the code
6. ✅ Enhance and customize!

---

## 💡 Pro Tips

- Keep the backend terminal open while using the frontend
- The status indicator shows if API is connected
- Try the batch feature with multiple emails
- Add more training data to improve accuracy
- Check the browser console for errors (F12)

---

## 📞 Need Help?

1. Check the appropriate documentation file
2. Review error messages in terminal
3. Verify all dependencies are installed
4. Try restarting the API server
5. Check if port 5000 is available

---

**Ready to classify some emails?** 🚀

Start with: [QUICKSTART.md](QUICKSTART.md)

Happy coding! ✨
