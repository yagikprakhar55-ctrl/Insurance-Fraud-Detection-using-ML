"""
Insurance Fraud Detection - Complete Pipeline Runner
Runs the entire fraud detection pipeline from training to dashboard generation
"""

import subprocess
import sys
import os
from datetime import datetime

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80 + "\n")

def run_script(script_name, description):
    """Run a Python script and handle errors"""
    print_header(f"STEP: {description}")
    print(f"Running: {script_name}\n")
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=False,
            text=True,
            check=True
        )
        print(f"\n✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error in {description}")
        print(f"Error: {e}")
        return False
    except FileNotFoundError:
        print(f"\n❌ Script not found: {script_name}")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print_header("CHECKING DEPENDENCIES")
    
    required_packages = [
        'pandas', 'numpy', 'sklearn', 'xgboost', 
        'matplotlib', 'seaborn', 'joblib', 'imblearn'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies installed!")
    return True

def check_data_files():
    """Check if required data files exist"""
    print_header("CHECKING DATA FILES")
    
    required_files = ['insurance_data.csv']
    
    missing = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - NOT FOUND")
            missing.append(file)
    
    if missing:
        print(f"\n⚠️  Missing files: {', '.join(missing)}")
        return False
    
    print("\n✅ All data files present!")
    return True

def main():
    """Run the complete pipeline"""
    start_time = datetime.now()
    
    print("\n" + "="*80)
    print("  INSURANCE FRAUD DETECTION - COMPLETE PIPELINE")
    print("="*80)
    print(f"\nStarted at: {start_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Please install dependencies first: pip install -r requirements.txt")
        return
    
    # Check data files
    if not check_data_files():
        print("\n❌ Please ensure insurance_data.csv is in the current directory")
        return
    
    # Pipeline steps
    steps = [
        ("data_exploration.py", "Data Exploration"),
        ("train_model.py", "Model Training"),
        ("model_evaluation.py", "Model Evaluation"),
        ("predict.py", "Fraud Prediction"),
        ("fraud_dashboard.py", "Dashboard Generation")
    ]
    
    # Track results
    results = []
    
    # Run each step
    for script, description in steps:
        success = run_script(script, description)
        results.append((description, success))
        
        if not success:
            print(f"\n⚠️  Pipeline stopped at: {description}")
            print("Fix the error and run again, or run individual scripts.")
            break
    
    # Summary
    end_time = datetime.now()
    duration = end_time - start_time
    
    print_header("PIPELINE SUMMARY")
    
    for description, success in results:
        status = "✅ SUCCESS" if success else "❌ FAILED"
        print(f"{status} - {description}")
    
    print(f"\nTotal time: {duration.seconds // 60} minutes {duration.seconds % 60} seconds")
    
    if all(success for _, success in results):
        print("\n🎉 COMPLETE PIPELINE FINISHED SUCCESSFULLY!")
        print("\nGenerated files:")
        print("  - models/ (trained model files)")
        print("  - eda_visualizations.png")
        print("  - feature_importance.png")
        print("  - confusion_matrix.png")
        print("  - roc_curve.png")
        print("  - precision_recall_curve.png")
        print("  - threshold_analysis.png")
        print("  - fraud_predictions_*.csv")
        print("  - fraud_dashboard.html")
        print("\n📊 Open fraud_dashboard.html in your browser to view results!")
    else:
        print("\n⚠️  Pipeline completed with errors. Check the output above.")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Pipeline interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        sys.exit(1)
