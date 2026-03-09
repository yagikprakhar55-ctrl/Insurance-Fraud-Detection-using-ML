# Insurance Fraud Detection System - File Index

## 📚 Documentation Files

| File | Description | When to Read |
|------|-------------|--------------|
| **README.md** | Complete system documentation | First time setup, detailed reference |
| **QUICKSTART.md** | 5-minute quick start guide | Getting started quickly |
| **PROJECT_SUMMARY.md** | High-level project overview | Understanding the system |
| **INDEX.md** | This file - navigation guide | Finding specific files |

## 🐍 Python Scripts

### Core Pipeline Scripts

| File | Purpose | Usage | Output |
|------|---------|-------|--------|
| **run_all.py** | Run complete pipeline | `python run_all.py` | All outputs below |
| **data_exploration.py** | Explore and analyze data | `python data_exploration.py` | eda_visualizations.png |
| **train_model.py** | Train ML models | `python train_model.py` | models/*.pkl, feature_importance.png |
| **predict.py** | Make fraud predictions | `python predict.py` | fraud_predictions_*.csv |

### Advanced Scripts

| File | Purpose | Usage | Output |
|------|---------|-------|--------|
| **model_evaluation.py** | Detailed model analysis | `python model_evaluation.py` | Multiple PNG files, CSV reports |
| **batch_predict.py** | Process multiple files | `python batch_predict.py --input file.csv` | batch_results/ folder |
| **fraud_dashboard.py** | Generate HTML dashboard | `python fraud_dashboard.py` | fraud_dashboard.html |

### API Scripts

| File | Purpose | Usage | Port |
|------|---------|-------|------|
| **api_server.py** | REST API server | `python api_server.py` | http://localhost:5000 |
| **test_api.py** | Test API endpoints | `python test_api.py` | N/A |

## 📊 Data Files

| File | Description | Rows | Key Fields |
|------|-------------|------|------------|
| **insurance_data.csv** | Insurance claims data | 10,002 | Transaction ID, Claim Amount, Customer Info |
| **employee_data.csv** | Employee/Agent data | 1,202 | Agent ID, Name, Banking Info |
| **vendor_data.csv** | Vendor information | 602 | Vendor ID, Name, Address |

## 📦 Configuration Files

| File | Purpose |
|------|---------|
| **requirements.txt** | Python package dependencies |
| **.gitignore** | Git ignore rules |

## 📁 Generated Directories

| Directory | Created By | Contains |
|-----------|------------|----------|
| **models/** | train_model.py | Trained model files (*.pkl) |
| **batch_results/** | batch_predict.py | Batch processing outputs |

## 🖼️ Generated Visualizations

| File | Created By | Shows |
|------|------------|-------|
| **eda_visualizations.png** | data_exploration.py | Data distribution charts |
| **feature_importance.png** | train_model.py | Most important features |
| **confusion_matrix.png** | model_evaluation.py | Prediction accuracy matrix |
| **roc_curve.png** | model_evaluation.py | ROC curve |
| **precision_recall_curve.png** | model_evaluation.py | Precision-Recall curve |
| **threshold_analysis.png** | model_evaluation.py | Threshold optimization |

## 📄 Generated Reports

| File | Created By | Contains |
|------|------------|----------|
| **fraud_predictions_*.csv** | predict.py | All predictions with probabilities |
| **fraud_dashboard.html** | fraud_dashboard.py | Interactive dashboard |
| **false_positives.csv** | model_evaluation.py | Incorrectly flagged claims |
| **false_negatives.csv** | model_evaluation.py | Missed fraud cases |

## 🚀 Quick Navigation

### I want to...

**Get started quickly**
→ Read QUICKSTART.md
→ Run `python run_all.py`

**Understand the system**
→ Read PROJECT_SUMMARY.md
→ Read README.md

**Train a model**
→ Run `python train_model.py`

**Make predictions**
→ Run `python predict.py`

**Evaluate performance**
→ Run `python model_evaluation.py`

**Create a dashboard**
→ Run `python fraud_dashboard.py`

**Deploy as API**
→ Run `python api_server.py`
→ Test with `python test_api.py`

**Process multiple files**
→ Run `python batch_predict.py --input folder/`

**Explore the data**
→ Run `python data_exploration.py`

## 📖 Learning Path

### Beginner
1. Read QUICKSTART.md
2. Run `python run_all.py`
3. Open fraud_dashboard.html
4. Review generated visualizations

### Intermediate
1. Read README.md
2. Run scripts individually
3. Examine model_evaluation.py output
4. Adjust thresholds in predict.py

### Advanced
1. Read PROJECT_SUMMARY.md
2. Modify feature engineering in train_model.py
3. Tune model hyperparameters
4. Deploy API with api_server.py
5. Integrate with existing systems

## 🔧 Troubleshooting Guide

| Problem | Check This File | Solution |
|---------|----------------|----------|
| Import errors | requirements.txt | `pip install -r requirements.txt` |
| Model not found | train_model.py | Run training first |
| Poor accuracy | model_evaluation.py | Review metrics, retrain |
| API won't start | api_server.py | Check port 5000 availability |
| No predictions | predict.py | Ensure model exists |

## 📞 Support Resources

1. **Documentation**: README.md (comprehensive)
2. **Quick Help**: QUICKSTART.md (fast answers)
3. **Overview**: PROJECT_SUMMARY.md (big picture)
4. **Code Comments**: All .py files (inline help)

## 🎯 Common Workflows

### Daily Operations
```bash
python batch_predict.py --input daily_claims.csv
python fraud_dashboard.py
```

### Weekly Review
```bash
python model_evaluation.py
# Review false_positives.csv and false_negatives.csv
```

### Monthly Retraining
```bash
python train_model.py
python model_evaluation.py
python predict.py
```

### API Deployment
```bash
python api_server.py  # Keep running
# In another terminal:
python test_api.py    # Test endpoints
```

## 📊 File Size Reference

| Category | Files | Total Size |
|----------|-------|------------|
| Scripts | 8 Python files | ~75 KB |
| Documentation | 4 Markdown files | ~30 KB |
| Data | 3 CSV files | ~5 MB |
| Models | 4 PKL files | ~10 MB (after training) |

## ✅ Checklist for New Users

- [ ] Read QUICKSTART.md
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Verify data files exist (insurance_data.csv)
- [ ] Run complete pipeline: `python run_all.py`
- [ ] Open fraud_dashboard.html in browser
- [ ] Review generated visualizations
- [ ] Read README.md for details
- [ ] Experiment with individual scripts

## 🎓 Script Complexity Levels

| Level | Scripts |
|-------|---------|
| **Beginner** | run_all.py, predict.py, fraud_dashboard.py |
| **Intermediate** | data_exploration.py, model_evaluation.py, batch_predict.py |
| **Advanced** | train_model.py, api_server.py, test_api.py |

---

**Last Updated:** March 8, 2026

**Version:** 1.0

**Total Files:** 15 (8 Python scripts + 4 documentation + 3 data files)
