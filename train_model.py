"""
Insurance Fraud Detection - Model Training
This script trains machine learning models to detect insurance fraud
"""

import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

class FraudDetectionModel:
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.model = None
        self.feature_names = None
        
    def load_data(self):
        """Load and prepare the data"""
        print("Loading data...")
        df = pd.read_csv('insurance_data.csv')
        print(f"Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
        return df
    
    def create_fraud_label(self, df):
        """Create fraud label based on claim status and suspicious patterns"""
        print("\nCreating fraud labels...")
        
        # Primary indicator: Denied claims
        df['FRAUD'] = (df['CLAIM_STATUS'] == 'D').astype(int)
        
        fraud_count = df['FRAUD'].sum()
        print(f"Fraud cases identified: {fraud_count} ({fraud_count/len(df)*100:.2f}%)")
        
        return df
    
    def feature_engineering(self, df):
        """Create new features from existing data"""
        print("\nEngineering features...")
        
        # Convert dates to datetime
        df['TXN_DATE_TIME'] = pd.to_datetime(df['TXN_DATE_TIME'])
        df['POLICY_EFF_DT'] = pd.to_datetime(df['POLICY_EFF_DT'])
        df['LOSS_DT'] = pd.to_datetime(df['LOSS_DT'])
        df['REPORT_DT'] = pd.to_datetime(df['REPORT_DT'])
        
        # Time-based features
        df['DAYS_LOSS_TO_REPORT'] = (df['REPORT_DT'] - df['LOSS_DT']).dt.days
        df['POLICY_AGE_DAYS'] = (df['LOSS_DT'] - df['POLICY_EFF_DT']).dt.days
        df['REPORT_MONTH'] = df['REPORT_DT'].dt.month
        df['REPORT_DAY_OF_WEEK'] = df['REPORT_DT'].dt.dayofweek
        
        # Financial features
        df['CLAIM_TO_PREMIUM_RATIO'] = df['CLAIM_AMOUNT'] / (df['PREMIUM_AMOUNT'] + 1)
        df['HIGH_CLAIM'] = (df['CLAIM_AMOUNT'] > df['CLAIM_AMOUNT'].quantile(0.90)).astype(int)
        
        # Risk features
        df['QUICK_REPORT'] = (df['DAYS_LOSS_TO_REPORT'] <= 1).astype(int)
        df['NO_POLICE_REPORT'] = (df['POLICE_REPORT_AVAILABLE'] == 0).astype(int)
        
        print(f"Features created. Total columns: {df.shape[1]}")
        return df
    
    def prepare_features(self, df):
        """Prepare features for modeling"""
        print("\nPreparing features...")
        
        # Select features for modeling
        numeric_features = [
            'PREMIUM_AMOUNT', 'CLAIM_AMOUNT', 'AGE', 'TENURE',
            'NO_OF_FAMILY_MEMBERS', 'INCIDENT_HOUR_OF_THE_DAY',
            'DAYS_LOSS_TO_REPORT', 'POLICY_AGE_DAYS', 'CLAIM_TO_PREMIUM_RATIO',
            'REPORT_MONTH', 'REPORT_DAY_OF_WEEK'
        ]
        
        categorical_features = [
            'INSURANCE_TYPE', 'MARITAL_STATUS', 'EMPLOYMENT_STATUS',
            'RISK_SEGMENTATION', 'HOUSE_TYPE', 'SOCIAL_CLASS',
            'CUSTOMER_EDUCATION_LEVEL', 'INCIDENT_SEVERITY',
            'AUTHORITY_CONTACTED', 'ANY_INJURY', 'POLICE_REPORT_AVAILABLE',
            'HIGH_CLAIM', 'QUICK_REPORT', 'NO_POLICE_REPORT'
        ]
        
        # Handle missing values
        for col in numeric_features:
            if col in df.columns:
                df[col].fillna(df[col].median(), inplace=True)
        
        for col in categorical_features:
            if col in df.columns:
                df[col].fillna('Unknown', inplace=True)
        
        # Encode categorical variables
        for col in categorical_features:
            if col in df.columns:
                le = LabelEncoder()
                df[col] = le.fit_transform(df[col].astype(str))
                self.label_encoders[col] = le
        
        # Combine features
        feature_columns = [col for col in numeric_features + categorical_features if col in df.columns]
        X = df[feature_columns].copy()

        y = df['FRAUD']
        
        self.feature_names = feature_columns
        print(f"Features prepared: {len(feature_columns)} features")
        
        return X, y
    
    def train_models(self, X_train, X_test, y_train, y_test):
        """Train multiple models and compare performance"""
        print("\n" + "="*80)
        print("TRAINING MODELS")
        print("="*80)
        
        # Handle class imbalance with SMOTE
        print("\nApplying SMOTE for class balancing...")
        smote = SMOTE(random_state=42)
        X_train_balanced, y_train_balanced = smote.fit_resample(X_train, y_train)
        print(f"After SMOTE - Fraud cases: {y_train_balanced.sum()}, Non-fraud: {len(y_train_balanced) - y_train_balanced.sum()}")
        
        models = {
            'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
            'XGBoost': XGBClassifier(n_estimators=100, random_state=42, eval_metric='logloss')
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            model.fit(X_train_balanced, y_train_balanced)
            
            # Predictions
            y_pred = model.predict(X_test)
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            
            # Metrics
            print(f"\n{name} Results:")
            print(classification_report(y_test, y_pred))
            
            try:
                auc_score = roc_auc_score(y_test, y_pred_proba)
                print(f"ROC-AUC Score: {auc_score:.4f}")
                results[name] = {'model': model, 'auc': auc_score, 'predictions': y_pred}
            except:
                results[name] = {'model': model, 'auc': 0, 'predictions': y_pred}
        
        # Select best model
        best_model_name = max(results, key=lambda x: results[x]['auc'])
        self.model = results[best_model_name]['model']
        print(f"\nBest Model: {best_model_name}")
        
        return results
    
    def plot_feature_importance(self):
        """Plot feature importance"""
        if hasattr(self.model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': self.feature_names,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False).head(15)
            
            plt.figure(figsize=(10, 6))
            plt.barh(importance_df['feature'], importance_df['importance'])
            plt.xlabel('Importance')
            plt.title('Top 15 Feature Importances')
            plt.gca().invert_yaxis()
            plt.tight_layout()
            plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
            print("\nFeature importance plot saved to 'feature_importance.png'")
    
    def save_model(self):
        """Save the trained model and preprocessors"""
        print("\nSaving model...")
        joblib.dump(self.model, 'models/fraud_detection_model.pkl')
        joblib.dump(self.scaler, 'models/scaler.pkl')
        joblib.dump(self.label_encoders, 'models/label_encoders.pkl')
        joblib.dump(self.feature_names, 'models/feature_names.pkl')
        print("Model saved successfully!")

def main():
    # Initialize model
    fraud_model = FraudDetectionModel()
    
    # Load and prepare data
    df = fraud_model.load_data()
    df = fraud_model.create_fraud_label(df)
    df = fraud_model.feature_engineering(df)
    
    # Prepare features
    X, y = fraud_model.prepare_features(df)
    
    # Split data
    print("\nSplitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Training set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Scale features
    print("\nScaling features...")
    X_train_scaled = fraud_model.scaler.fit_transform(X_train)
    X_test_scaled = fraud_model.scaler.transform(X_test)
    
    # Train models
    results = fraud_model.train_models(X_train_scaled, X_test_scaled, y_train, y_test)
    
    # Plot feature importance
    try:
        fraud_model.plot_feature_importance()
    except Exception as e:
        print(f"Could not plot feature importance: {e}")
    
    # Save model
    import os
    os.makedirs('models', exist_ok=True)
    fraud_model.save_model()
    
    print("\n" + "="*80)
    print("TRAINING COMPLETE")
    print("="*80)

if __name__ == "__main__":
    main()
