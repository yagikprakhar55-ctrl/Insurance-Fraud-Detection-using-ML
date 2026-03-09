"""
Insurance Fraud Detection - Prediction Script
This script loads the trained model and makes predictions on new data
"""

import pandas as pd
import numpy as np
from datetime import datetime
import joblib
import warnings
warnings.filterwarnings('ignore')

class FraudPredictor:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.label_encoders = None
        self.feature_names = None
        
    def load_model(self):
        """Load the trained model and preprocessors"""
        print("Loading model...")
        try:
            self.model = joblib.load('models/fraud_detection_model.pkl')
            self.scaler = joblib.load('models/scaler.pkl')
            self.label_encoders = joblib.load('models/label_encoders.pkl')
            self.feature_names = joblib.load('models/feature_names.pkl')
            print("Model loaded successfully!")
        except Exception as e:
            print(f"Error loading model: {e}")
            raise
    
    def preprocess_data(self, df):
        """Preprocess new data for prediction"""
        print("\nPreprocessing data...")
        
        # Convert dates to datetime
        df['TXN_DATE_TIME'] = pd.to_datetime(df['TXN_DATE_TIME'])
        df['POLICY_EFF_DT'] = pd.to_datetime(df['POLICY_EFF_DT'])
        df['LOSS_DT'] = pd.to_datetime(df['LOSS_DT'])
        df['REPORT_DT'] = pd.to_datetime(df['REPORT_DT'])
        
        # Create engineered features
        df['DAYS_LOSS_TO_REPORT'] = (df['REPORT_DT'] - df['LOSS_DT']).dt.days
        df['POLICY_AGE_DAYS'] = (df['LOSS_DT'] - df['POLICY_EFF_DT']).dt.days
        df['REPORT_MONTH'] = df['REPORT_DT'].dt.month
        df['REPORT_DAY_OF_WEEK'] = df['REPORT_DT'].dt.dayofweek
        df['CLAIM_TO_PREMIUM_RATIO'] = df['CLAIM_AMOUNT'] / (df['PREMIUM_AMOUNT'] + 1)
        df['HIGH_CLAIM'] = (df['CLAIM_AMOUNT'] > df['CLAIM_AMOUNT'].quantile(0.90)).astype(int)
        df['QUICK_REPORT'] = (df['DAYS_LOSS_TO_REPORT'] <= 1).astype(int)
        df['NO_POLICE_REPORT'] = (df['POLICE_REPORT_AVAILABLE'] == 0).astype(int)
        
        # Handle missing values
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if col in df.columns:
                df[col].fillna(df[col].median(), inplace=True)
        
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if col in df.columns:
                df[col].fillna('Unknown', inplace=True)
        
        # Encode categorical variables
        for col, encoder in self.label_encoders.items():
            if col in df.columns:
                # Handle unseen categories
                df[col] = df[col].astype(str)
                df[col] = df[col].apply(lambda x: x if x in encoder.classes_ else 'Unknown')
                
                # Add 'Unknown' to encoder if not present
                if 'Unknown' not in encoder.classes_:
                    encoder.classes_ = np.append(encoder.classes_, 'Unknown')
                
                df[col] = encoder.transform(df[col])
        
        # Select features
        X = df[self.feature_names]
        
        return X
    
    def predict(self, df):
        """Make predictions on new data"""
        print("\nMaking predictions...")
        
        # Preprocess
        X = self.preprocess_data(df)
        
        # Scale
        X_scaled = self.scaler.transform(X)
        
        # Predict
        predictions = self.model.predict(X_scaled)
        probabilities = self.model.predict_proba(X_scaled)[:, 1]
        
        # Add predictions to dataframe
        df['FRAUD_PREDICTION'] = predictions
        df['FRAUD_PROBABILITY'] = probabilities
        df['RISK_LEVEL'] = pd.cut(probabilities, 
                                   bins=[0, 0.3, 0.7, 1.0], 
                                   labels=['Low', 'Medium', 'High'])
        
        return df
    
    def generate_report(self, df):
        """Generate prediction report"""
        print("\n" + "="*80)
        print("FRAUD DETECTION REPORT")
        print("="*80)
        
        total_claims = len(df)
        fraud_detected = df['FRAUD_PREDICTION'].sum()
        fraud_percentage = (fraud_detected / total_claims) * 100
        
        print(f"\nTotal Claims Analyzed: {total_claims}")
        print(f"Potential Fraud Cases: {fraud_detected} ({fraud_percentage:.2f}%)")
        
        print("\nRisk Level Distribution:")
        print(df['RISK_LEVEL'].value_counts())
        
        print("\nTop 10 High-Risk Claims:")
        high_risk = df.nlargest(10, 'FRAUD_PROBABILITY')[
            ['TRANSACTION_ID', 'CUSTOMER_NAME', 'CLAIM_AMOUNT', 
             'FRAUD_PROBABILITY', 'RISK_LEVEL']
        ]
        print(high_risk.to_string(index=False))
        
        # Save results
        output_file = f'fraud_predictions_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        df.to_csv(output_file, index=False)
        print(f"\nPredictions saved to '{output_file}'")

def main():
    # Initialize predictor
    predictor = FraudPredictor()
    
    # Load model
    predictor.load_model()
    
    # Load new data (using the same file for demo, but this would be new claims)
    print("\nLoading data for prediction...")
    df = pd.read_csv('insurance_data.csv')
    print(f"Loaded {len(df)} claims for analysis")
    
    # Make predictions
    df_with_predictions = predictor.predict(df)
    
    # Generate report
    predictor.generate_report(df_with_predictions)
    
    print("\n" + "="*80)
    print("PREDICTION COMPLETE")
    print("="*80)

if __name__ == "__main__":
    main()
