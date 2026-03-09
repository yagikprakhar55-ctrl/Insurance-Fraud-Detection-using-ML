"""
Insurance Fraud Detection - Web Application
Interactive web interface for fraud prediction
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
from datetime import datetime
import joblib
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

app = Flask(__name__)

# Global variables for model
model = None
scaler = None
label_encoders = None
feature_names = None

def load_model():
    """Load the trained model"""
    global model, scaler, label_encoders, feature_names
    
    try:
        model = joblib.load('models/fraud_detection_model.pkl')
        scaler = joblib.load('models/scaler.pkl')
        label_encoders = joblib.load('models/label_encoders.pkl')
        feature_names = joblib.load('models/feature_names.pkl')
        print("✅ Model loaded successfully!")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

def preprocess_claim(claim_data):
    """Preprocess a single claim for prediction"""
    df = pd.DataFrame([claim_data])
    
    # Convert dates
    date_columns = ['POLICY_EFF_DT', 'LOSS_DT', 'REPORT_DT']
    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    
    # Create engineered features
    if 'REPORT_DT' in df.columns and 'LOSS_DT' in df.columns:
        df['DAYS_LOSS_TO_REPORT'] = (df['REPORT_DT'] - df['LOSS_DT']).dt.days
    else:
        df['DAYS_LOSS_TO_REPORT'] = 0
    
    if 'LOSS_DT' in df.columns and 'POLICY_EFF_DT' in df.columns:
        df['POLICY_AGE_DAYS'] = (df['LOSS_DT'] - df['POLICY_EFF_DT']).dt.days
    else:
        df['POLICY_AGE_DAYS'] = 0
    
    if 'REPORT_DT' in df.columns:
        df['REPORT_MONTH'] = df['REPORT_DT'].dt.month
        df['REPORT_DAY_OF_WEEK'] = df['REPORT_DT'].dt.dayofweek
    else:
        df['REPORT_MONTH'] = 1
        df['REPORT_DAY_OF_WEEK'] = 0
    
    if 'CLAIM_AMOUNT' in df.columns and 'PREMIUM_AMOUNT' in df.columns:
        df['CLAIM_TO_PREMIUM_RATIO'] = df['CLAIM_AMOUNT'] / (df['PREMIUM_AMOUNT'] + 1)
    else:
        df['CLAIM_TO_PREMIUM_RATIO'] = 0
    
    df['HIGH_CLAIM'] = 0
    df['QUICK_REPORT'] = 1 if df['DAYS_LOSS_TO_REPORT'].iloc[0] <= 1 else 0
    df['NO_POLICE_REPORT'] = 1 if claim_data.get('POLICE_REPORT_AVAILABLE', 0) == 0 else 0
    
    # Handle missing values
    for col in df.columns:
        if df[col].dtype in ['float64', 'int64']:
            df[col].fillna(0, inplace=True)
        else:
            df[col].fillna('Unknown', inplace=True)
    
    # Encode categorical variables
    for col, encoder in label_encoders.items():
        if col in df.columns:
            df[col] = df[col].astype(str)
            if df[col].iloc[0] not in encoder.classes_:
                df[col] = 'Unknown'
            
            if 'Unknown' not in encoder.classes_:
                encoder.classes_ = np.append(encoder.classes_, 'Unknown')
            
            df[col] = encoder.transform(df[col])
    
    # Ensure all features exist
    for feature in feature_names:
        if feature not in df.columns:
            df[feature] = 0
    
    X = df[feature_names]
    
    return X

@app.route('/')
def home():
    """Home page with prediction form"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction request"""
    try:
        # Get form data
        claim_data = {
            'PREMIUM_AMOUNT': float(request.form.get('premium_amount', 0)),
            'CLAIM_AMOUNT': float(request.form.get('claim_amount', 0)),
            'AGE': int(request.form.get('age', 0)),
            'TENURE': int(request.form.get('tenure', 0)),
            'NO_OF_FAMILY_MEMBERS': int(request.form.get('family_members', 0)),
            'INCIDENT_HOUR_OF_THE_DAY': int(request.form.get('incident_hour', 0)),
            'INSURANCE_TYPE': request.form.get('insurance_type', 'Health'),
            'MARITAL_STATUS': request.form.get('marital_status', 'Y'),
            'EMPLOYMENT_STATUS': request.form.get('employment_status', 'Y'),
            'RISK_SEGMENTATION': request.form.get('risk_segmentation', 'L'),
            'HOUSE_TYPE': request.form.get('house_type', 'Own'),
            'SOCIAL_CLASS': request.form.get('social_class', 'MI'),
            'CUSTOMER_EDUCATION_LEVEL': request.form.get('education', 'Bachelor'),
            'INCIDENT_SEVERITY': request.form.get('incident_severity', 'Minor Loss'),
            'AUTHORITY_CONTACTED': request.form.get('authority_contacted', 'Police'),
            'ANY_INJURY': int(request.form.get('any_injury', 0)),
            'POLICE_REPORT_AVAILABLE': int(request.form.get('police_report', 1)),
            'POLICY_EFF_DT': request.form.get('policy_date', '2020-01-01'),
            'LOSS_DT': request.form.get('loss_date', '2024-01-01'),
            'REPORT_DT': request.form.get('report_date', '2024-01-02')
        }
        
        # Preprocess
        X = preprocess_claim(claim_data)
        
        # Scale
        X_scaled = scaler.transform(X)
        
        # Predict
        prediction = model.predict(X_scaled)[0]
        probability = model.predict_proba(X_scaled)[0, 1]
        
        # Determine risk level
        if probability < 0.3:
            risk_level = 'Low'
            risk_color = 'success'
            recommendation = 'Claim appears legitimate. Proceed with standard processing.'
        elif probability < 0.7:
            risk_level = 'Medium'
            risk_color = 'warning'
            recommendation = 'Moderate fraud risk detected. Recommend manual review before approval.'
        else:
            risk_level = 'High'
            risk_color = 'danger'
            recommendation = 'High fraud risk detected! Immediate investigation required before processing.'
        
        # Return result
        result = {
            'success': True,
            'fraud_prediction': int(prediction),
            'fraud_probability': float(probability),
            'fraud_percentage': f"{probability * 100:.2f}",
            'risk_level': risk_level,
            'risk_color': risk_color,
            'recommendation': recommendation,
            'claim_amount': f"${claim_data['CLAIM_AMOUNT']:,.2f}",
            'premium_amount': f"${claim_data['PREMIUM_AMOUNT']:,.2f}"
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    
    # Load model on startup
    if load_model():
        print("\n" + "="*70)
        print("🚀 Starting Fraud Detection Web Application...")
        print("="*70)
        print("\n📊 Open your browser and go to: http://localhost:5000")
        print("\n✅ Model loaded and ready for predictions!")
        print("\nPress CTRL+C to stop the server\n")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("\n❌ Failed to load model. Please train the model first:")
        print("   python train_model.py")
