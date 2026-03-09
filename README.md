# Insurance Fraud Detection System

A machine learning-based system to detect fraudulent insurance claims using historical claim data.

## Overview

This project implements a complete fraud detection pipeline that:
- Analyzes insurance claim patterns
- Engineers relevant features from raw data
- Trains multiple ML models (Logistic Regression, Random Forest, XGBoost)
- Handles class imbalance using SMOTE
- Provides fraud probability scores and risk levels
- Generates detailed prediction reports

## Project Structure

```
├── data_exploration.py          # Exploratory Data Analysis
├── train_model.py              # Model training pipeline
├── predict.py                  # Prediction and inference
├── model_evaluation.py         # Detailed model evaluation
├── batch_predict.py            # Batch processing for multiple files
├── api_server.py               # REST API server (Flask)
├── test_api.py                 # API testing script
├── requirements.txt            # Python dependencies
├── insurance_data.csv          # Input data
├── employee_data.csv           # Employee reference data
├── vendor_data.csv             # Vendor reference data
├── models/                     # Saved models directory
│   ├── fraud_detection_model.pkl
│   ├── scaler.pkl
│   ├── label_encoders.pkl
│   └── feature_names.pkl
├── batch_results/              # Batch processing results
└── README.md                   # This file
```

## Installation

1. **Install Python 3.8+** (if not already installed)

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Step 1: Explore the Data

Run exploratory data analysis to understand the dataset:

```bash
python data_exploration.py
```

This will:
- Display dataset statistics
- Analyze claim patterns
- Identify fraud indicators
- Generate visualizations (saved as `eda_visualizations.png`)

### Step 2: Train the Model

Train the fraud detection models:

```bash
python train_model.py
```

This will:
- Load and preprocess the data
- Create fraud labels based on claim status
- Engineer features (time-based, financial, risk indicators)
- Handle class imbalance with SMOTE
- Train multiple models (Logistic Regression, Random Forest, XGBoost)
- Compare model performance
- Save the best model to `models/` directory
- Generate feature importance plot (saved as `feature_importance.png`)

**Expected Output:**
- Model performance metrics (Precision, Recall, F1-Score, ROC-AUC)
- Confusion matrix
- Best model selection
- Saved model files

### Step 3: Make Predictions

Use the trained model to detect fraud in new claims:

```bash
python predict.py
```

This will:
- Load the trained model
- Process new claim data
- Generate fraud predictions and probability scores
- Assign risk levels (Low, Medium, High)
- Create a detailed report
- Save predictions to CSV file with timestamp

**Output:**
- Total claims analyzed
- Number of potential fraud cases
- Risk level distribution
- Top 10 high-risk claims
- CSV file with all predictions

### Step 4: Evaluate Model Performance

Run detailed model evaluation:

```bash
python model_evaluation.py
```

This will:
- Generate classification report with precision, recall, F1-score
- Create confusion matrix visualization
- Plot ROC curve and Precision-Recall curve
- Analyze different probability thresholds
- Identify false positives and false negatives
- Save all visualizations and analysis reports

**Output Files:**
- `confusion_matrix.png`
- `roc_curve.png`
- `precision_recall_curve.png`
- `threshold_analysis.png`
- `false_positives.csv`
- `false_negatives.csv`

### Step 5: Batch Processing (Optional)

Process multiple claim files at once:

```bash
# Process a single file
python batch_predict.py --input insurance_data.csv --output batch_results

# Process all CSV files in a directory
python batch_predict.py --input ./claims_folder --pattern "*.csv" --output batch_results
```

This will:
- Process multiple files automatically
- Generate summary statistics across all files
- Save high-risk claims separately
- Create comprehensive batch report

### Step 6: Generate Dashboard (Optional)

Create an interactive HTML dashboard:

```bash
python fraud_dashboard.py
```

Or specify a predictions file:

```bash
python fraud_dashboard.py fraud_predictions_20240308_120000.csv
```

This will:
- Generate comprehensive statistics
- Create visualizations (pie charts, bar charts, distributions)
- Show top high-risk claims
- Calculate financial impact
- Save as `fraud_dashboard.html`

Open the HTML file in your browser to view the interactive dashboard!

### Step 7: REST API (Optional)

Start the fraud detection API server:

```bash
python api_server.py
```

The API will be available at `http://localhost:5000`

**Test the API:**
```bash
# In another terminal
python test_api.py
```

**API Endpoints:**
- `GET /` - API information
- `GET /health` - Health check
- `POST /predict` - Predict single claim
- `POST /predict_batch` - Predict multiple claims

**Example API Usage:**
```python
import requests

claim = {
    "PREMIUM_AMOUNT": 150.0,
    "CLAIM_AMOUNT": 25000,
    "AGE": 35,
    # ... other fields
}

response = requests.post("http://localhost:5000/predict", json=claim)
print(response.json())
```

## Features Used for Fraud Detection

### Engineered Features:
- **DAYS_LOSS_TO_REPORT**: Time between incident and report
- **POLICY_AGE_DAYS**: How long the policy has been active
- **CLAIM_TO_PREMIUM_RATIO**: Ratio of claim amount to premium
- **QUICK_REPORT**: Claims reported within 1 day
- **HIGH_CLAIM**: Claims in top 10% by amount
- **NO_POLICE_REPORT**: Claims without police documentation

### Original Features:
- Premium and claim amounts
- Customer demographics (age, marital status, employment)
- Incident details (severity, time, location)
- Policy information (type, tenure)
- Investigation details (police report, injuries)

## Fraud Detection Logic

The system identifies potential fraud based on:

1. **Claim Status**: Denied claims (CLAIM_STATUS = 'D') are labeled as fraud
2. **Suspicious Patterns**:
   - High claim-to-premium ratios
   - Quick reporting after incident
   - Missing police reports
   - Unusual incident timing
   - High claim amounts relative to policy

## Model Performance

The system trains three models and selects the best performer:

- **Logistic Regression**: Fast baseline model
- **Random Forest**: Handles non-linear relationships
- **XGBoost**: High-performance gradient boosting

Models are evaluated using:
- Precision, Recall, F1-Score
- ROC-AUC Score
- Confusion Matrix

## Risk Levels

Predictions include risk levels based on fraud probability:
- **Low Risk**: Probability < 0.3
- **Medium Risk**: Probability 0.3 - 0.7
- **High Risk**: Probability > 0.7

## Customization

### Adjusting Fraud Threshold

Edit `predict.py` to change risk level thresholds:

```python
df['RISK_LEVEL'] = pd.cut(probabilities, 
                          bins=[0, 0.3, 0.7, 1.0],  # Adjust these values
                          labels=['Low', 'Medium', 'High'])
```

### Adding New Features

Edit `train_model.py` in the `feature_engineering()` method:

```python
# Add your custom features
df['YOUR_FEATURE'] = # your calculation
```

### Changing Model Parameters

Edit `train_model.py` in the `train_models()` method:

```python
'XGBoost': XGBClassifier(
    n_estimators=200,      # Increase trees
    max_depth=6,           # Adjust depth
    learning_rate=0.1,     # Adjust learning rate
    random_state=42
)
```

## Data Privacy

This system processes sensitive personal information. Ensure:
- Data is stored securely
- Access is restricted to authorized personnel
- Predictions are used ethically
- Compliance with data protection regulations (GDPR, CCPA, etc.)

## Troubleshooting

### Issue: "Model file not found"
**Solution**: Run `train_model.py` first to create the model files

### Issue: "Memory error during training"
**Solution**: Reduce dataset size or use sampling:
```python
df = df.sample(frac=0.5, random_state=42)  # Use 50% of data
```

### Issue: "Poor model performance"
**Solution**: 
- Collect more fraud examples
- Adjust SMOTE parameters
- Try different model hyperparameters
- Add more relevant features

## Future Enhancements

- [ ] Real-time fraud detection API
- [ ] Deep learning models (Neural Networks)
- [ ] Anomaly detection using Isolation Forest
- [ ] Integration with claim management systems
- [ ] Dashboard for fraud monitoring
- [ ] Automated model retraining pipeline
- [ ] Explainable AI (SHAP values) for predictions

## License

This project is for educational and internal use only.

## Contact

For questions or issues, please contact your data science team.
