"""
Insurance Fraud Detection - Model Evaluation
This script provides detailed model evaluation and performance analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    classification_report, confusion_matrix, roc_curve, auc,
    precision_recall_curve, average_precision_score
)
import joblib
import warnings
warnings.filterwarnings('ignore')

class ModelEvaluator:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.feature_names = None
        
    def load_model(self):
        """Load the trained model"""
        print("Loading model...")
        self.model = joblib.load('models/fraud_detection_model.pkl')
        self.scaler = joblib.load('models/scaler.pkl')
        self.feature_names = joblib.load('models/feature_names.pkl')
        print("Model loaded successfully!")
    
    def load_test_data(self):
        """Load and prepare test data"""
        print("\nLoading test data...")
        df = pd.read_csv('insurance_data.csv')
        
        # Create fraud label
        df['FRAUD'] = (df['CLAIM_STATUS'] == 'D').astype(int)
        
        # Feature engineering (same as training)
        df['TXN_DATE_TIME'] = pd.to_datetime(df['TXN_DATE_TIME'])
        df['POLICY_EFF_DT'] = pd.to_datetime(df['POLICY_EFF_DT'])
        df['LOSS_DT'] = pd.to_datetime(df['LOSS_DT'])
        df['REPORT_DT'] = pd.to_datetime(df['REPORT_DT'])
        
        df['DAYS_LOSS_TO_REPORT'] = (df['REPORT_DT'] - df['LOSS_DT']).dt.days
        df['POLICY_AGE_DAYS'] = (df['LOSS_DT'] - df['POLICY_EFF_DT']).dt.days
        df['REPORT_MONTH'] = df['REPORT_DT'].dt.month
        df['REPORT_DAY_OF_WEEK'] = df['REPORT_DT'].dt.dayofweek
        df['CLAIM_TO_PREMIUM_RATIO'] = df['CLAIM_AMOUNT'] / (df['PREMIUM_AMOUNT'] + 1)
        df['HIGH_CLAIM'] = (df['CLAIM_AMOUNT'] > df['CLAIM_AMOUNT'].quantile(0.90)).astype(int)
        df['QUICK_REPORT'] = (df['DAYS_LOSS_TO_REPORT'] <= 1).astype(int)
        df['NO_POLICE_REPORT'] = (df['POLICE_REPORT_AVAILABLE'] == 0).astype(int)
        
        # Load label encoders
        label_encoders = joblib.load('models/label_encoders.pkl')
        
        # Handle missing values and encode categorical variables
        for col in self.feature_names:
            if col in df.columns:
                if df[col].dtype in ['float64', 'int64']:
                    df[col].fillna(df[col].median(), inplace=True)
                else:
                    df[col].fillna('Unknown', inplace=True)
                    # Encode categorical
                    if col in label_encoders:
                        le = label_encoders[col]
                        df[col] = df[col].astype(str)
                        df[col] = df[col].apply(lambda x: x if x in le.classes_ else 'Unknown')
                        if 'Unknown' not in le.classes_:
                            le.classes_ = np.append(le.classes_, 'Unknown')
                        df[col] = le.transform(df[col])
        
        # Select features
        X = df[self.feature_names]
        y = df['FRAUD']
        
        return X, y, df
    
    def plot_confusion_matrix(self, y_true, y_pred):
        """Plot confusion matrix"""
        cm = confusion_matrix(y_true, y_pred)
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=['Non-Fraud', 'Fraud'],
                    yticklabels=['Non-Fraud', 'Fraud'])
        plt.title('Confusion Matrix')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        
        # Add percentages
        total = cm.sum()
        for i in range(2):
            for j in range(2):
                plt.text(j+0.5, i+0.7, f'({cm[i,j]/total*100:.1f}%)', 
                        ha='center', va='center', fontsize=10, color='gray')
        
        plt.tight_layout()
        plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
        print("Confusion matrix saved to 'confusion_matrix.png'")
    
    def plot_roc_curve(self, y_true, y_pred_proba):
        """Plot ROC curve"""
        fpr, tpr, thresholds = roc_curve(y_true, y_pred_proba)
        roc_auc = auc(fpr, tpr)
        
        plt.figure(figsize=(8, 6))
        plt.plot(fpr, tpr, color='darkorange', lw=2, 
                label=f'ROC curve (AUC = {roc_auc:.3f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random')
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('Receiver Operating Characteristic (ROC) Curve')
        plt.legend(loc="lower right")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig('roc_curve.png', dpi=300, bbox_inches='tight')
        print("ROC curve saved to 'roc_curve.png'")
    
    def plot_precision_recall_curve(self, y_true, y_pred_proba):
        """Plot Precision-Recall curve"""
        precision, recall, thresholds = precision_recall_curve(y_true, y_pred_proba)
        avg_precision = average_precision_score(y_true, y_pred_proba)
        
        plt.figure(figsize=(8, 6))
        plt.plot(recall, precision, color='blue', lw=2,
                label=f'PR curve (AP = {avg_precision:.3f})')
        plt.xlabel('Recall')
        plt.ylabel('Precision')
        plt.title('Precision-Recall Curve')
        plt.legend(loc="lower left")
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig('precision_recall_curve.png', dpi=300, bbox_inches='tight')
        print("Precision-Recall curve saved to 'precision_recall_curve.png'")
    
    def plot_threshold_analysis(self, y_true, y_pred_proba):
        """Analyze different probability thresholds"""
        thresholds = np.arange(0.1, 1.0, 0.05)
        precisions = []
        recalls = []
        f1_scores = []
        
        for threshold in thresholds:
            y_pred = (y_pred_proba >= threshold).astype(int)
            
            tp = np.sum((y_pred == 1) & (y_true == 1))
            fp = np.sum((y_pred == 1) & (y_true == 0))
            fn = np.sum((y_pred == 0) & (y_true == 1))
            
            precision = tp / (tp + fp) if (tp + fp) > 0 else 0
            recall = tp / (tp + fn) if (tp + fn) > 0 else 0
            f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
            
            precisions.append(precision)
            recalls.append(recall)
            f1_scores.append(f1)
        
        plt.figure(figsize=(10, 6))
        plt.plot(thresholds, precisions, label='Precision', marker='o')
        plt.plot(thresholds, recalls, label='Recall', marker='s')
        plt.plot(thresholds, f1_scores, label='F1-Score', marker='^')
        plt.xlabel('Probability Threshold')
        plt.ylabel('Score')
        plt.title('Performance Metrics vs Probability Threshold')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig('threshold_analysis.png', dpi=300, bbox_inches='tight')
        print("Threshold analysis saved to 'threshold_analysis.png'")
    
    def analyze_false_positives_negatives(self, df, y_true, y_pred, y_pred_proba):
        """Analyze false positives and false negatives"""
        df_analysis = df.copy()
        df_analysis['TRUE_LABEL'] = y_true
        df_analysis['PREDICTED_LABEL'] = y_pred
        df_analysis['FRAUD_PROBABILITY'] = y_pred_proba
        
        # False Positives (predicted fraud, but actually not fraud)
        false_positives = df_analysis[
            (df_analysis['TRUE_LABEL'] == 0) & 
            (df_analysis['PREDICTED_LABEL'] == 1)
        ]
        
        # False Negatives (predicted not fraud, but actually fraud)
        false_negatives = df_analysis[
            (df_analysis['TRUE_LABEL'] == 1) & 
            (df_analysis['PREDICTED_LABEL'] == 0)
        ]
        
        print("\n" + "="*80)
        print("FALSE POSITIVES ANALYSIS")
        print("="*80)
        print(f"Total False Positives: {len(false_positives)}")
        if len(false_positives) > 0:
            print("\nTop 5 False Positives (High confidence, but wrong):")
            fp_top = false_positives.nlargest(5, 'FRAUD_PROBABILITY')[
                ['TRANSACTION_ID', 'CUSTOMER_NAME', 'CLAIM_AMOUNT', 
                 'INSURANCE_TYPE', 'FRAUD_PROBABILITY']
            ]
            print(fp_top.to_string(index=False))
        
        print("\n" + "="*80)
        print("FALSE NEGATIVES ANALYSIS")
        print("="*80)
        print(f"Total False Negatives: {len(false_negatives)}")
        if len(false_negatives) > 0:
            print("\nTop 5 False Negatives (Missed fraud cases):")
            fn_top = false_negatives.nsmallest(5, 'FRAUD_PROBABILITY')[
                ['TRANSACTION_ID', 'CUSTOMER_NAME', 'CLAIM_AMOUNT', 
                 'INSURANCE_TYPE', 'FRAUD_PROBABILITY']
            ]
            print(fn_top.to_string(index=False))
        
        # Save to CSV
        false_positives.to_csv('false_positives.csv', index=False)
        false_negatives.to_csv('false_negatives.csv', index=False)
        print("\nFalse positives saved to 'false_positives.csv'")
        print("False negatives saved to 'false_negatives.csv'")
    
    def generate_evaluation_report(self, y_true, y_pred, y_pred_proba):
        """Generate comprehensive evaluation report"""
        print("\n" + "="*80)
        print("MODEL EVALUATION REPORT")
        print("="*80)
        
        print("\nClassification Report:")
        print(classification_report(y_true, y_pred, 
                                   target_names=['Non-Fraud', 'Fraud']))
        
        # ROC-AUC Score
        roc_auc = auc(*roc_curve(y_true, y_pred_proba)[:2])
        print(f"\nROC-AUC Score: {roc_auc:.4f}")
        
        # Average Precision
        avg_precision = average_precision_score(y_true, y_pred_proba)
        print(f"Average Precision Score: {avg_precision:.4f}")
        
        # Confusion Matrix
        cm = confusion_matrix(y_true, y_pred)
        tn, fp, fn, tp = cm.ravel()
        
        print("\nConfusion Matrix Breakdown:")
        print(f"True Negatives:  {tn:6d} (Correctly identified non-fraud)")
        print(f"False Positives: {fp:6d} (Incorrectly flagged as fraud)")
        print(f"False Negatives: {fn:6d} (Missed fraud cases)")
        print(f"True Positives:  {tp:6d} (Correctly identified fraud)")
        
        # Additional metrics
        specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
        sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
        
        print(f"\nSpecificity (True Negative Rate): {specificity:.4f}")
        print(f"Sensitivity (True Positive Rate): {sensitivity:.4f}")

def main():
    evaluator = ModelEvaluator()
    
    # Load model
    evaluator.load_model()
    
    # Load test data
    X, y, df = evaluator.load_test_data()
    
    # Scale features
    X_scaled = evaluator.scaler.transform(X)
    
    # Make predictions
    print("\nMaking predictions...")
    y_pred = evaluator.model.predict(X_scaled)
    y_pred_proba = evaluator.model.predict_proba(X_scaled)[:, 1]
    
    # Generate evaluation report
    evaluator.generate_evaluation_report(y, y_pred, y_pred_proba)
    
    # Create visualizations
    print("\n" + "="*80)
    print("CREATING VISUALIZATIONS")
    print("="*80)
    
    evaluator.plot_confusion_matrix(y, y_pred)
    evaluator.plot_roc_curve(y, y_pred_proba)
    evaluator.plot_precision_recall_curve(y, y_pred_proba)
    evaluator.plot_threshold_analysis(y, y_pred_proba)
    
    # Analyze errors
    evaluator.analyze_false_positives_negatives(df, y, y_pred, y_pred_proba)
    
    print("\n" + "="*80)
    print("EVALUATION COMPLETE")
    print("="*80)

if __name__ == "__main__":
    main()
