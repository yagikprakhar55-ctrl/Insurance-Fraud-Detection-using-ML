"""
Test script for the Fraud Detection API
"""

import requests
import json
from datetime import datetime, timedelta

# API endpoint
API_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_single_prediction():
    """Test single claim prediction"""
    print("Testing /predict endpoint...")
    
    # Sample claim data
    claim = {
        "TRANSACTION_ID": "TXN99999999",
        "CUSTOMER_ID": "A00099999",
        "POLICY_NUMBER": "PLC99999999",
        "POLICY_EFF_DT": "2020-01-01",
        "LOSS_DT": "2024-03-01",
        "REPORT_DT": "2024-03-02",
        "INSURANCE_TYPE": "Motor",
        "PREMIUM_AMOUNT": 150.0,
        "CLAIM_AMOUNT": 25000,
        "CUSTOMER_NAME": "Test Customer",
        "AGE": 35,
        "TENURE": 50,
        "EMPLOYMENT_STATUS": "Y",
        "NO_OF_FAMILY_MEMBERS": 3,
        "RISK_SEGMENTATION": "H",
        "HOUSE_TYPE": "Own",
        "SOCIAL_CLASS": "MI",
        "CUSTOMER_EDUCATION_LEVEL": "Bachelor",
        "INCIDENT_SEVERITY": "Total Loss",
        "AUTHORITY_CONTACTED": "Police",
        "ANY_INJURY": 0,
        "POLICE_REPORT_AVAILABLE": 0,
        "INCIDENT_HOUR_OF_THE_DAY": 2,
        "MARITAL_STATUS": "Y"
    }
    
    response = requests.post(f"{API_URL}/predict", json=claim)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_batch_prediction():
    """Test batch prediction"""
    print("Testing /predict_batch endpoint...")
    
    # Sample claims data
    claims = [
        {
            "TRANSACTION_ID": "TXN00000001",
            "PREMIUM_AMOUNT": 100.0,
            "CLAIM_AMOUNT": 5000,
            "AGE": 45,
            "TENURE": 60,
            "EMPLOYMENT_STATUS": "Y",
            "NO_OF_FAMILY_MEMBERS": 2,
            "INSURANCE_TYPE": "Health",
            "INCIDENT_SEVERITY": "Minor Loss",
            "ANY_INJURY": 0,
            "POLICE_REPORT_AVAILABLE": 1,
            "INCIDENT_HOUR_OF_THE_DAY": 10,
            "POLICY_EFF_DT": "2020-01-01",
            "LOSS_DT": "2024-03-01",
            "REPORT_DT": "2024-03-05",
            "MARITAL_STATUS": "Y",
            "RISK_SEGMENTATION": "L",
            "HOUSE_TYPE": "Own",
            "SOCIAL_CLASS": "MI",
            "CUSTOMER_EDUCATION_LEVEL": "Bachelor",
            "AUTHORITY_CONTACTED": "Police"
        },
        {
            "TRANSACTION_ID": "TXN00000002",
            "PREMIUM_AMOUNT": 150.0,
            "CLAIM_AMOUNT": 50000,
            "AGE": 30,
            "TENURE": 10,
            "EMPLOYMENT_STATUS": "Y",
            "NO_OF_FAMILY_MEMBERS": 4,
            "INSURANCE_TYPE": "Motor",
            "INCIDENT_SEVERITY": "Total Loss",
            "ANY_INJURY": 1,
            "POLICE_REPORT_AVAILABLE": 0,
            "INCIDENT_HOUR_OF_THE_DAY": 3,
            "POLICY_EFF_DT": "2024-02-01",
            "LOSS_DT": "2024-03-01",
            "REPORT_DT": "2024-03-01",
            "MARITAL_STATUS": "N",
            "RISK_SEGMENTATION": "H",
            "HOUSE_TYPE": "Rent",
            "SOCIAL_CLASS": "LI",
            "CUSTOMER_EDUCATION_LEVEL": "High School",
            "AUTHORITY_CONTACTED": "None"
        }
    ]
    
    response = requests.post(f"{API_URL}/predict_batch", json=claims)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def main():
    print("="*80)
    print("FRAUD DETECTION API TEST")
    print("="*80)
    print(f"Testing API at: {API_URL}\n")
    
    try:
        # Test health
        test_health()
        
        # Test single prediction
        test_single_prediction()
        
        # Test batch prediction
        test_batch_prediction()
        
        print("="*80)
        print("ALL TESTS COMPLETED")
        print("="*80)
        
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API. Make sure the server is running.")
        print("Start the server with: python api_server.py")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
