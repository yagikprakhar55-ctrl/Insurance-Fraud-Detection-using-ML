"""
Insurance Fraud Detection - Batch Prediction
Process multiple claim files and generate fraud reports
"""

import pandas as pd
import numpy as np
import os
import glob
from datetime import datetime
import joblib
import argparse
import warnings
warnings.filterwarnings('ignore')

class BatchFraudPredictor:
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
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def preprocess_data(self, df):
        """Preprocess data for prediction"""
        # Convert dates to datetime
        date_columns = ['TXN_DATE_TIME', 'POLICY_EFF_DT', 'LOSS_DT', 'REPORT_DT']
        for col in date_columns:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')
        
        # Create engineered features
        if 'REPORT_DT' in df.columns and 'LOSS_DT' in df.columns:
            df['DAYS_LOSS_TO_REPORT'] = (df['REPORT_DT'] - df['LOSS_DT']).dt.days
        
        if 'LOSS_DT' in df.columns and 'POLICY_EFF_DT' in df.columns:
            df['POLICY_AGE_DAYS'] = (df['LOSS_DT'] - df['POLICY_EFF_DT']).dt.days
        
        if 'REPORT_DT' in df.columns:
            df['REPORT_MONTH'] = df['REPORT_DT'].dt.month
            df['REPORT_DAY_OF_WEEK'] = df['REPORT_DT'].dt.dayofweek
        
        if 'CLAIM_AMOUNT' in df.columns and 'PREMIUM_AMOUNT' in df.columns:
            df['CLAIM_TO_PREMIUM_RATIO'] = df['CLAIM_AMOUNT'] / (df['PREMIUM_AMOUNT'] + 1)
        
        if 'CLAIM_AMOUNT' in df.columns:
            df['HIGH_CLAIM'] = (df['CLAIM_AMOUNT'] > df['CLAIM_AMOUNT'].quantile(0.90)).astype(int)
        
        if 'DAYS_LOSS_TO_REPORT' in df.columns:
            df['QUICK_REPORT'] = (df['DAYS_LOSS_TO_REPORT'] <= 1).astype(int)
        
        if 'POLICE_REPORT_AVAILABLE' in df.columns:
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
                df[col] = df[col].astype(str)
                df[col] = df[col].apply(lambda x: x if x in encoder.classes_ else 'Unknown')
                
                if 'Unknown' not in encoder.classes_:
                    encoder.classes_ = np.append(encoder.classes_, 'Unknown')
                
                df[col] = encoder.transform(df[col])
        
        # Select features
        missing_features = [f for f in self.feature_names if f not in df.columns]
        if missing_features:
            print(f"Warning: Missing features: {missing_features}")
            for feature in missing_features:
                df[feature] = 0
        
        X = df[self.feature_names]
        
        return X
    
    def predict_file(self, file_path):
        """Process a single file and make predictions"""
        print(f"\nProcessing: {file_path}")
        
        try:
            # Load data
            df = pd.read_csv(file_path)
            print(f"Loaded {len(df)} records")
            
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
            
            return df, True
            
        except Exception as e:
            print(f"Error processing file: {e}")
            return None, False
    
    def generate_summary_report(self, all_results):
        """Generate summary report for all processed files"""
        print("\n" + "="*80)
        print("BATCH PROCESSING SUMMARY")
        print("="*80)
        
        total_claims = sum(len(df) for df in all_results)
        total_fraud = sum(df['FRAUD_PREDICTION'].sum() for df in all_results)
        
        print(f"\nTotal Files Processed: {len(all_results)}")
        print(f"Total Claims Analyzed: {total_claims}")
        print(f"Total Fraud Cases Detected: {total_fraud} ({total_fraud/total_claims*100:.2f}%)")
        
        # Risk level distribution
        all_data = pd.concat(all_results, ignore_index=True)
        print("\nOverall Risk Level Distribution:")
        print(all_data['RISK_LEVEL'].value_counts())
        
        # High risk summary
        high_risk = all_data[all_data['RISK_LEVEL'] == 'High']
        print(f"\nHigh Risk Claims: {len(high_risk)}")
        
        if len(high_risk) > 0:
            print("\nTop 10 Highest Risk Claims:")
            top_risk = high_risk.nlargest(10, 'FRAUD_PROBABILITY')
            
            display_cols = ['TRANSACTION_ID', 'CUSTOMER_NAME', 'CLAIM_AMOUNT', 
                          'FRAUD_PROBABILITY', 'RISK_LEVEL']
            display_cols = [col for col in display_cols if col in top_risk.columns]
            
            print(top_risk[display_cols].to_string(index=False))
        
        return all_data
    
    def save_results(self, all_data, output_dir='batch_results'):
        """Save batch processing results"""
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save all predictions
        output_file = os.path.join(output_dir, f'all_predictions_{timestamp}.csv')
        all_data.to_csv(output_file, index=False)
        print(f"\nAll predictions saved to: {output_file}")
        
        # Save high risk cases only
        high_risk = all_data[all_data['RISK_LEVEL'] == 'High']
        if len(high_risk) > 0:
            high_risk_file = os.path.join(output_dir, f'high_risk_claims_{timestamp}.csv')
            high_risk.to_csv(high_risk_file, index=False)
            print(f"High risk claims saved to: {high_risk_file}")
        
        # Save summary statistics
        summary_file = os.path.join(output_dir, f'summary_{timestamp}.txt')
        with open(summary_file, 'w') as f:
            f.write("FRAUD DETECTION BATCH PROCESSING SUMMARY\n")
            f.write("="*80 + "\n\n")
            f.write(f"Processing Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Claims: {len(all_data)}\n")
            f.write(f"Fraud Detected: {all_data['FRAUD_PREDICTION'].sum()}\n")
            f.write(f"Fraud Rate: {all_data['FRAUD_PREDICTION'].sum()/len(all_data)*100:.2f}%\n\n")
            f.write("Risk Level Distribution:\n")
            f.write(str(all_data['RISK_LEVEL'].value_counts()))
        
        print(f"Summary report saved to: {summary_file}")

def main():
    parser = argparse.ArgumentParser(description='Batch fraud detection for insurance claims')
    parser.add_argument('--input', type=str, default='insurance_data.csv',
                       help='Input file or directory containing CSV files')
    parser.add_argument('--output', type=str, default='batch_results',
                       help='Output directory for results')
    parser.add_argument('--pattern', type=str, default='*.csv',
                       help='File pattern to match (e.g., "claims_*.csv")')
    
    args = parser.parse_args()
    
    # Initialize predictor
    predictor = BatchFraudPredictor()
    
    # Load model
    if not predictor.load_model():
        print("Failed to load model. Please train the model first.")
        return
    
    # Find files to process
    if os.path.isfile(args.input):
        files = [args.input]
    elif os.path.isdir(args.input):
        files = glob.glob(os.path.join(args.input, args.pattern))
    else:
        print(f"Error: {args.input} is not a valid file or directory")
        return
    
    if not files:
        print(f"No files found matching pattern: {args.pattern}")
        return
    
    print(f"Found {len(files)} file(s) to process")
    
    # Process files
    all_results = []
    successful = 0
    failed = 0
    
    for file_path in files:
        result, success = predictor.predict_file(file_path)
        if success:
            all_results.append(result)
            successful += 1
        else:
            failed += 1
    
    print(f"\nProcessing complete: {successful} successful, {failed} failed")
    
    if all_results:
        # Generate summary
        all_data = predictor.generate_summary_report(all_results)
        
        # Save results
        predictor.save_results(all_data, args.output)
        
        print("\n" + "="*80)
        print("BATCH PROCESSING COMPLETE")
        print("="*80)
    else:
        print("No results to save")

if __name__ == "__main__":
    main()
