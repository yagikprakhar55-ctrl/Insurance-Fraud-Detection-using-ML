"""
Insurance Fraud Detection - REST API Server
Simple Flask API for real-time fraud detection
"""

from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
from datetime import datetime
import joblib
import warnings
warnings.filterwarnings('ignore')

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
        print("Model loaded successfully!")
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

def preprocess_claim(claim_data):
    """Preprocess a single claim for prediction"""
    df = pd.DataFrame([claim_data])
    
    # Convert dates
    date_columns = ['TXN_DATE_TIME', 'POLICY_EFF_DT', 'LOSS_DT', 'REPORT_DT']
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
    df['QUICK_REPORT'] = 0
    df['NO_POLICE_REPORT'] = 0
    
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
    """API home page"""
    return jsonify({
        'service': 'Insurance Fraud Detection API',
        'version': '1.0',
        'status': 'running',
        'endpoints': {
            '/predict': 'POST - Predict fraud for a single claim',
            '/predict_batch': 'POST - Predict fraud for multiple claims',
            '/health': 'GET - Check API health'
        }
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/predict', methods=['POST'])
def predict():
    """Predict fraud for a single claim"""
    try:
        # Get claim data from request
        claim_data = request.get_json()
        
        if not claim_data:
            return jsonify({'error': 'No data provided'}), 400
        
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
        elif probability < 0.7:
            risk_level = 'Medium'
        else:
            risk_level = 'High'
        
        # Return result
        result = {
            'fraud_prediction': int(prediction),
            'fraud_probability': float(probability),
            'risk_level': risk_level,
            'timestamp': datetime.now().isoformat(),
            'recommendation': 'Review required' if prediction == 1 else 'No action needed'
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/predict_batch', methods=['POST'])
def predict_batch():
    """Predict fraud for multiple claims"""
    try:
        # Get claims data from request
        claims_data = request.get_json()
        
        if not claims_data or not isinstance(claims_data, list):
            return jsonify({'error': 'Invalid data format. Expected list of claims'}), 400
        
        results = []
        
        for i, claim_data in enumerate(claims_data):
            try:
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
                elif probability < 0.7:
                    risk_level = 'Medium'
                else:
                    risk_level = 'High'
                
                result = {
                    'claim_index': i,
                    'fraud_prediction': int(prediction),
                    'fraud_probability': float(probability),
                    'risk_level': risk_level
                }
                
                results.append(result)
                
            except Exception as e:
                results.append({
                    'claim_index': i,
                    'error': str(e)
                })
        
        # Summary statistics
        successful = [r for r in results if 'error' not in r]
        fraud_count = sum(1 for r in successful if r['fraud_prediction'] == 1)
        
        response = {
            'total_claims': len(claims_data),
            'successful_predictions': len(successful),
            'fraud_detected': fraud_count,
            'fraud_rate': fraud_count / len(successful) if successful else 0,
            'results': results,
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Load model on startup
    if load_model():
        print("Starting Fraud Detection API...")
        print("API will be available at http://localhost:5000")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("Failed to load model. Please train the model first.")
