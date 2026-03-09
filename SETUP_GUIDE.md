# 🚀 Insurance Fraud Detection - Setup Guide for VS Code

## 📋 Prerequisites

Before starting, make sure you have:
- **Python 3.8 or higher** installed ([Download here](https://www.python.org/downloads/))
- **VS Code** installed ([Download here](https://code.visualstudio.com/))
- **Git** (optional, for cloning)

---

## 📦 Step 1: Get the Project Files

### Option A: If you received a ZIP file
1. Extract the ZIP file to a folder (e.g., `D:\insurance-fraud-detection`)
2. Remember this location

### Option B: If you have a Git repository
```bash
git clone <repository-url>
cd insurance-fraud-detection
```

---

## 🔧 Step 2: Open Project in VS Code

1. Open **VS Code**
2. Click **File** → **Open Folder**
3. Select the project folder
4. VS Code will open the project

---

## 🐍 Step 3: Set Up Python Environment

### 3.1 Install Python Extension (if not installed)
1. Click the **Extensions** icon (left sidebar) or press `Ctrl+Shift+X`
2. Search for "Python"
3. Install the **Python extension by Microsoft**

### 3.2 Select Python Interpreter
1. Press `Ctrl+Shift+P` to open Command Palette
2. Type "Python: Select Interpreter"
3. Choose your Python 3.8+ installation

---

## 📚 Step 4: Install Required Packages

### 4.1 Open Terminal in VS Code
- Press `` Ctrl+` `` (backtick) or
- Click **Terminal** → **New Terminal**

### 4.2 Verify Python Installation
```bash
python --version
```
Should show Python 3.8 or higher

### 4.3 Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- pandas (data manipulation)
- numpy (numerical computing)
- scikit-learn (machine learning)
- xgboost (gradient boosting)
- matplotlib & seaborn (visualization)
- flask (web framework)
- joblib (model persistence)
- imbalanced-learn (handling imbalanced data)

**Wait for installation to complete** (may take 2-5 minutes)

---

## ✅ Step 5: Verify Setup

Run the setup checker:
```bash
python check_setup.py
```

You should see:
```
✅ Python version is compatible (3.8+)
✅ All dependencies installed!
✅ All data files present!
✅ All scripts present!
```

If you see any ❌ errors, follow the instructions shown.

---

## 🎯 Step 6: Train the Model (First Time Only)

**Important:** You need to train the model before using the web app.

### Option A: Train Everything at Once (Recommended)
```bash
python run_all.py
```
This will:
- Explore the data
- Train the model
- Evaluate performance
- Make predictions
- Generate dashboard

**Time:** 1-2 minutes

### Option B: Train Model Only
```bash
python train_model.py
```

**Time:** 30-60 seconds

---

## 🌐 Step 7: Run the Web Application

### 7.1 Start the Web Server
In VS Code terminal, run:
```bash
python web_app.py
```

You should see:
```
✅ Model loaded successfully!
======================================================================
🚀 Starting Fraud Detection Web Application...
======================================================================

📊 Open your browser and go to: http://localhost:5000

✅ Model loaded and ready for predictions!
```

### 7.2 Open in Browser
1. Open your web browser (Chrome, Firefox, Edge)
2. Go to: **http://localhost:5000**
3. You'll see the fraud detection form

### 7.3 Test the Application
1. The form has example data pre-filled
2. Click **"Check for Fraud"** button
3. See the fraud prediction result instantly!

---

## 🛑 Step 8: Stop the Server

When done, press `Ctrl+C` in the VS Code terminal to stop the server.

---

## 📁 Project Structure

```
insurance-fraud-detection/
├── web_app.py              ← Main web application
├── templates/
│   └── index.html          ← Web interface
├── models/                 ← Trained models (created after training)
├── data files:
│   ├── insurance_data.csv  ← Main data
│   ├── employee_data.csv
│   └── vendor_data.csv
├── requirements.txt        ← Python packages
├── check_setup.py          ← Setup verification
├── train_model.py          ← Model training
├── run_all.py              ← Complete pipeline
└── Documentation:
    ├── SETUP_GUIDE.md      ← This file
    ├── README.md           ← Full documentation
    └── QUICKSTART.md       ← Quick reference
```

---

## 🎓 Usage Guide

### For Web Interface:
```bash
python web_app.py
# Then open: http://localhost:5000
```

### For Batch Predictions:
```bash
python predict.py
# Generates: fraud_predictions_TIMESTAMP.csv
```

### For Dashboard:
```bash
python fraud_dashboard.py
# Generates: fraud_dashboard.html
```

### For API Server:
```bash
python api_server.py
# API available at: http://localhost:5000
```

---

## 🐛 Troubleshooting

### Problem: "Python not found"
**Solution:** Install Python 3.8+ from python.org and add to PATH

### Problem: "pip not found"
**Solution:** 
```bash
python -m pip install --upgrade pip
```

### Problem: "Module not found" errors
**Solution:**
```bash
pip install -r requirements.txt
```

### Problem: "Model file not found"
**Solution:** Train the model first:
```bash
python train_model.py
```

### Problem: Port 5000 already in use
**Solution:** Edit `web_app.py`, change line:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```
to:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```
Then use: http://localhost:5001

### Problem: "Permission denied" on Windows
**Solution:** Run VS Code as Administrator

---

## 💡 Tips for VS Code

### Useful Keyboard Shortcuts:
- `` Ctrl+` `` - Open/close terminal
- `Ctrl+Shift+P` - Command palette
- `Ctrl+B` - Toggle sidebar
- `F5` - Run/Debug Python file
- `Ctrl+C` - Stop running program (in terminal)

### Recommended VS Code Extensions:
- Python (Microsoft)
- Pylance (Microsoft)
- Python Indent
- autoDocstring

---

## 📊 What Each Script Does

| Script | Purpose | When to Use |
|--------|---------|-------------|
| `web_app.py` | Web interface | Interactive fraud checking |
| `train_model.py` | Train ML model | First time or monthly retraining |
| `predict.py` | Batch predictions | Process CSV files |
| `run_all.py` | Complete pipeline | First time setup |
| `check_setup.py` | Verify installation | Before starting |
| `fraud_dashboard.py` | Generate HTML dashboard | Visual reports |
| `api_server.py` | REST API | System integration |

---

## 🎯 Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] VS Code installed
- [ ] Project folder opened in VS Code
- [ ] Python extension installed in VS Code
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Setup verified (`python check_setup.py`)
- [ ] Model trained (`python train_model.py` or `python run_all.py`)
- [ ] Web app running (`python web_app.py`)
- [ ] Browser opened to http://localhost:5000
- [ ] Successfully predicted fraud! ✅

---

## 📞 Need Help?

1. **Check setup:** `python check_setup.py`
2. **Read documentation:** Open `README.md`
3. **Quick reference:** Open `QUICKSTART.md`
4. **View all files:** Open `INDEX.md`

---

## 🎉 Success!

If you can:
1. ✅ Run `python web_app.py` without errors
2. ✅ Open http://localhost:5000 in browser
3. ✅ See the fraud detection form
4. ✅ Get prediction results

**Congratulations! The system is working perfectly!** 🚀

---

## 📝 Notes

- **First time setup:** Takes 5-10 minutes
- **Model training:** Takes 1-2 minutes
- **Web app startup:** Takes 2-3 seconds
- **Predictions:** Instant (milliseconds)

---

**Version:** 1.0  
**Last Updated:** March 2026  
**Python Required:** 3.8+  
**Platform:** Windows, Mac, Linux
