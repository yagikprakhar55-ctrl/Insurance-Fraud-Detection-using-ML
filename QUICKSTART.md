# Quick Start Guide

Get your fraud detection system up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

1. **Check your setup:**
```bash
python check_setup.py
```

This will verify:
- Python version (3.8+)
- Required packages
- Data files
- Scripts

2. **Install dependencies (if needed):**
```bash
pip install -r requirements.txt
```

## Quick Start - Two Options

### Option 1: Run Everything at Once (Easiest!)

```bash
python run_all.py
```

This single command will:
1. Check dependencies and data files
2. Explore the data
3. Train the model
4. Evaluate performance
5. Make predictions
6. Generate dashboard

Wait 5-10 minutes and you're done! 🎉

### Option 2: Step-by-Step (3 Steps)

### Step 1: Train the Model (2-3 minutes)

```bash
python train_model.py
```

Wait for training to complete. You'll see:
- Data loading and preprocessing
- Model training progress
- Performance metrics
- "TRAINING COMPLETE" message

### Step 2: Make Predictions (30 seconds)

```bash
python predict.py
```

You'll get:
- Fraud detection report
- High-risk claims list
- CSV file with all predictions

### Step 3: View Results

Check the generated files:
- `fraud_predictions_YYYYMMDD_HHMMSS.csv` - All predictions
- `feature_importance.png` - Most important fraud indicators

## What's Next?

### Evaluate Model Performance
```bash
python model_evaluation.py
```

### Process Multiple Files
```bash
python batch_predict.py --input your_claims.csv
```

### Start API Server
```bash
python api_server.py
```

Then test it:
```bash
python test_api.py
```

## Understanding the Output

### Fraud Probability
- **0.0 - 0.3**: Low risk (likely legitimate)
- **0.3 - 0.7**: Medium risk (review recommended)
- **0.7 - 1.0**: High risk (investigate immediately)

### Risk Levels
- **Low**: No immediate action needed
- **Medium**: Flag for review
- **High**: Priority investigation required

## Common Issues

### "Model file not found"
**Solution**: Run `python train_model.py` first

### "Module not found"
**Solution**: Run `pip install -r requirements.txt`

### "Out of memory"
**Solution**: Reduce dataset size or close other applications

## Need Help?

1. Check the full README.md for detailed documentation
2. Review the code comments in each script
3. Contact your data science team

## Tips for Best Results

1. **More data = better accuracy**: Train with at least 1000+ claims
2. **Update regularly**: Retrain monthly with new fraud patterns
3. **Review predictions**: Don't rely 100% on automation
4. **Adjust thresholds**: Tune based on your risk tolerance

## Example Workflow

```bash
# 1. Explore your data
python data_exploration.py

# 2. Train the model
python train_model.py

# 3. Evaluate performance
python model_evaluation.py

# 4. Make predictions
python predict.py

# 5. Process new claims daily
python batch_predict.py --input daily_claims.csv
```

That's it! You're ready to detect fraud! 🎉
