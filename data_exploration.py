"""
Insurance Fraud Detection - Data Exploration
This script performs exploratory data analysis on insurance claims data
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

def load_data():
    """Load the insurance data"""
    print("Loading data...")
    df = pd.read_csv('insurance_data.csv')
    print(f"Data loaded: {df.shape[0]} rows, {df.shape[1]} columns\n")
    return df

def basic_info(df):
    """Display basic information about the dataset"""
    print("="*80)
    print("BASIC DATASET INFORMATION")
    print("="*80)
    print("\nDataset Shape:", df.shape)
    print("\nColumn Names and Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    print("\nBasic Statistics:")
    print(df.describe())

def analyze_claims(df):
    """Analyze claim patterns"""
    print("\n" + "="*80)
    print("CLAIM ANALYSIS")
    print("="*80)
    
    print("\nClaim Status Distribution:")
    print(df['CLAIM_STATUS'].value_counts())
    
    print("\nInsurance Type Distribution:")
    print(df['INSURANCE_TYPE'].value_counts())
    
    print("\nIncident Severity Distribution:")
    print(df['INCIDENT_SEVERITY'].value_counts())
    
    print("\nClaim Amount Statistics:")
    print(df['CLAIM_AMOUNT'].describe())
    
    print("\nPremium Amount Statistics:")
    print(df['PREMIUM_AMOUNT'].describe())

def identify_fraud_indicators(df):
    """Identify potential fraud indicators"""
    print("\n" + "="*80)
    print("FRAUD INDICATORS")
    print("="*80)
    
    # Denied claims (potential fraud)
    denied_claims = df[df['CLAIM_STATUS'] == 'D']
    print(f"\nDenied Claims: {len(denied_claims)} ({len(denied_claims)/len(df)*100:.2f}%)")
    
    # High claim amounts
    high_claims = df[df['CLAIM_AMOUNT'] > df['CLAIM_AMOUNT'].quantile(0.95)]
    print(f"High Claims (>95th percentile): {len(high_claims)}")
    
    # Claims with injuries
    injury_claims = df[df['ANY_INJURY'] == 1]
    print(f"Claims with Injuries: {len(injury_claims)}")
    
    # Claims without police report
    no_police = df[df['POLICE_REPORT_AVAILABLE'] == 0]
    print(f"Claims without Police Report: {len(no_police)}")

def save_visualizations(df):
    """Create and save visualizations"""
    print("\n" + "="*80)
    print("CREATING VISUALIZATIONS")
    print("="*80)
    
    # Create figure with subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Claim amount distribution
    axes[0, 0].hist(df['CLAIM_AMOUNT'], bins=50, edgecolor='black')
    axes[0, 0].set_title('Claim Amount Distribution')
    axes[0, 0].set_xlabel('Claim Amount')
    axes[0, 0].set_ylabel('Frequency')
    
    # Insurance type distribution
    df['INSURANCE_TYPE'].value_counts().plot(kind='bar', ax=axes[0, 1])
    axes[0, 1].set_title('Insurance Type Distribution')
    axes[0, 1].set_xlabel('Insurance Type')
    axes[0, 1].set_ylabel('Count')
    
    # Claim status distribution
    df['CLAIM_STATUS'].value_counts().plot(kind='bar', ax=axes[1, 0], color=['green', 'red'])
    axes[1, 0].set_title('Claim Status Distribution')
    axes[1, 0].set_xlabel('Status (A=Approved, D=Denied)')
    axes[1, 0].set_ylabel('Count')
    
    # Incident severity distribution
    df['INCIDENT_SEVERITY'].value_counts().plot(kind='bar', ax=axes[1, 1])
    axes[1, 1].set_title('Incident Severity Distribution')
    axes[1, 1].set_xlabel('Severity')
    axes[1, 1].set_ylabel('Count')
    
    plt.tight_layout()
    plt.savefig('eda_visualizations.png', dpi=300, bbox_inches='tight')
    print("Visualizations saved to 'eda_visualizations.png'")

if __name__ == "__main__":
    # Load data
    df = load_data()
    
    # Perform analysis
    basic_info(df)
    analyze_claims(df)
    identify_fraud_indicators(df)
    
    # Create visualizations
    try:
        save_visualizations(df)
    except Exception as e:
        print(f"Could not create visualizations: {e}")
    
    print("\n" + "="*80)
    print("EXPLORATION COMPLETE")
    print("="*80)
