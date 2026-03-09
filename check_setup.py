"""
Setup Verification Script
Checks if everything is ready to run the fraud detection system
"""

import sys
import os

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def check_python_version():
    """Check Python version"""
    print_header("PYTHON VERSION")
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version is compatible (3.8+)")
        return True
    else:
        print("❌ Python 3.8 or higher required")
        return False

def check_packages():
    """Check if required packages are installed"""
    print_header("REQUIRED PACKAGES")
    
    packages = {
        'pandas': 'Data manipulation',
        'numpy': 'Numerical computing',
        'sklearn': 'Machine learning (scikit-learn)',
        'xgboost': 'Gradient boosting',
        'matplotlib': 'Plotting',
        'seaborn': 'Statistical visualization',
        'joblib': 'Model persistence',
        'imblearn': 'Imbalanced learning',
        'flask': 'API server (optional)',
        'requests': 'HTTP requests (optional)'
    }
    
    installed = []
    missing = []
    
    for package, description in packages.items():
        try:
            __import__(package)
            print(f"✅ {package:15s} - {description}")
            installed.append(package)
        except ImportError:
            print(f"❌ {package:15s} - {description} [NOT INSTALLED]")
            missing.append(package)
    
    print(f"\nInstalled: {len(installed)}/{len(packages)}")
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\nTo install missing packages:")
        print("  pip install -r requirements.txt")
        return False
    
    return True

def check_data_files():
    """Check if required data files exist"""
    print_header("DATA FILES")
    
    files = {
        'insurance_data.csv': 'Insurance claims data (REQUIRED)',
        'employee_data.csv': 'Employee data (optional)',
        'vendor_data.csv': 'Vendor data (optional)'
    }
    
    found = []
    missing = []
    
    for filename, description in files.items():
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            size_mb = size / (1024 * 1024)
            print(f"✅ {filename:25s} - {description} ({size_mb:.2f} MB)")
            found.append(filename)
        else:
            print(f"❌ {filename:25s} - {description} [NOT FOUND]")
            missing.append(filename)
    
    print(f"\nFound: {len(found)}/{len(files)}")
    
    if 'insurance_data.csv' not in found:
        print("\n⚠️  insurance_data.csv is REQUIRED to run the system")
        return False
    
    return True

def check_scripts():
    """Check if all scripts are present"""
    print_header("PYTHON SCRIPTS")
    
    scripts = [
        'data_exploration.py',
        'train_model.py',
        'predict.py',
        'model_evaluation.py',
        'batch_predict.py',
        'api_server.py',
        'test_api.py',
        'fraud_dashboard.py',
        'run_all.py'
    ]
    
    found = []
    missing = []
    
    for script in scripts:
        if os.path.exists(script):
            print(f"✅ {script}")
            found.append(script)
        else:
            print(f"❌ {script} [NOT FOUND]")
            missing.append(script)
    
    print(f"\nFound: {len(found)}/{len(scripts)}")
    
    if missing:
        print(f"\n⚠️  Missing scripts: {', '.join(missing)}")
        return False
    
    return True

def check_documentation():
    """Check if documentation files exist"""
    print_header("DOCUMENTATION")
    
    docs = [
        'README.md',
        'QUICKSTART.md',
        'PROJECT_SUMMARY.md',
        'INDEX.md'
    ]
    
    found = []
    
    for doc in docs:
        if os.path.exists(doc):
            print(f"✅ {doc}")
            found.append(doc)
        else:
            print(f"⚠️  {doc} [NOT FOUND]")
    
    print(f"\nFound: {len(found)}/{len(docs)}")
    return True

def check_models():
    """Check if models directory and trained models exist"""
    print_header("TRAINED MODELS")
    
    if not os.path.exists('models'):
        print("⚠️  models/ directory not found")
        print("   This is normal if you haven't trained a model yet")
        print("   Run: python train_model.py")
        return False
    
    model_files = [
        'fraud_detection_model.pkl',
        'scaler.pkl',
        'label_encoders.pkl',
        'feature_names.pkl'
    ]
    
    found = []
    
    for model_file in model_files:
        path = os.path.join('models', model_file)
        if os.path.exists(path):
            size = os.path.getsize(path)
            size_kb = size / 1024
            print(f"✅ {model_file:30s} ({size_kb:.1f} KB)")
            found.append(model_file)
        else:
            print(f"❌ {model_file:30s} [NOT FOUND]")
    
    if found:
        print(f"\nFound: {len(found)}/{len(model_files)}")
        if len(found) == len(model_files):
            print("✅ All model files present - ready for predictions!")
            return True
        else:
            print("⚠️  Some model files missing - retrain recommended")
            return False
    else:
        print("\n⚠️  No trained models found")
        print("   Run: python train_model.py")
        return False

def provide_next_steps(results):
    """Provide next steps based on check results"""
    print_header("NEXT STEPS")
    
    if all(results.values()):
        print("🎉 Everything is ready!")
        print("\nYou can now:")
        print("  1. Run complete pipeline: python run_all.py")
        print("  2. Or run individual scripts:")
        print("     - python data_exploration.py")
        print("     - python train_model.py")
        print("     - python predict.py")
        print("     - python fraud_dashboard.py")
    else:
        print("⚠️  Some issues need to be resolved:\n")
        
        if not results['python']:
            print("1. Upgrade Python to 3.8 or higher")
        
        if not results['packages']:
            print("2. Install required packages:")
            print("   pip install -r requirements.txt")
        
        if not results['data']:
            print("3. Ensure insurance_data.csv is in the current directory")
        
        if not results['scripts']:
            print("4. Ensure all Python scripts are present")
        
        if not results['models']:
            print("5. Train the model:")
            print("   python train_model.py")
        
        print("\nAfter resolving issues, run this script again:")
        print("  python check_setup.py")

def main():
    """Run all checks"""
    print("\n" + "="*70)
    print("  FRAUD DETECTION SYSTEM - SETUP VERIFICATION")
    print("="*70)
    
    results = {
        'python': check_python_version(),
        'packages': check_packages(),
        'data': check_data_files(),
        'scripts': check_scripts(),
        'documentation': check_documentation(),
        'models': check_models()
    }
    
    provide_next_steps(results)
    
    print("\n" + "="*70)
    
    # Return exit code
    if results['python'] and results['packages'] and results['data'] and results['scripts']:
        print("✅ SYSTEM READY")
        print("="*70 + "\n")
        return 0
    else:
        print("⚠️  SETUP INCOMPLETE")
        print("="*70 + "\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
