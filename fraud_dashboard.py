"""
Insurance Fraud Detection - Dashboard Generator
Creates a comprehensive HTML dashboard with fraud statistics and visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import base64
from io import BytesIO
import os

class FraudDashboard:
    def __init__(self, predictions_file):
        self.predictions_file = predictions_file
        self.df = None
        
    def load_data(self):
        """Load predictions data"""
        print(f"Loading data from {self.predictions_file}...")
        self.df = pd.read_csv(self.predictions_file)
        print(f"Loaded {len(self.df)} records")
        
    def create_visualizations(self):
        """Create all visualizations and return as base64 encoded strings"""
        visualizations = {}
        
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.facecolor'] = 'white'
        
        # 1. Fraud Distribution Pie Chart
        fig, ax = plt.subplots(figsize=(8, 6))
        fraud_counts = self.df['FRAUD_PREDICTION'].value_counts()
        colors = ['#2ecc71', '#e74c3c']
        ax.pie(fraud_counts, labels=['Legitimate', 'Fraud'], autopct='%1.1f%%',
               colors=colors, startangle=90)
        ax.set_title('Fraud vs Legitimate Claims', fontsize=14, fontweight='bold')
        visualizations['fraud_distribution'] = self._fig_to_base64(fig)
        plt.close()
        
        # 2. Risk Level Distribution
        fig, ax = plt.subplots(figsize=(8, 6))
        risk_counts = self.df['RISK_LEVEL'].value_counts()
        colors_risk = ['#2ecc71', '#f39c12', '#e74c3c']
        ax.bar(risk_counts.index, risk_counts.values, color=colors_risk)
        ax.set_title('Risk Level Distribution', fontsize=14, fontweight='bold')
        ax.set_xlabel('Risk Level')
        ax.set_ylabel('Number of Claims')
        for i, v in enumerate(risk_counts.values):
            ax.text(i, v + 10, str(v), ha='center', fontweight='bold')
        visualizations['risk_distribution'] = self._fig_to_base64(fig)
        plt.close()
        
        # 3. Fraud Probability Distribution
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(self.df['FRAUD_PROBABILITY'], bins=50, edgecolor='black', color='#3498db')
        ax.set_title('Fraud Probability Distribution', fontsize=14, fontweight='bold')
        ax.set_xlabel('Fraud Probability')
        ax.set_ylabel('Frequency')
        ax.axvline(x=0.5, color='red', linestyle='--', label='Threshold (0.5)')
        ax.legend()
        visualizations['probability_distribution'] = self._fig_to_base64(fig)
        plt.close()
        
        # 4. Claim Amount by Risk Level
        if 'CLAIM_AMOUNT' in self.df.columns:
            fig, ax = plt.subplots(figsize=(10, 6))
            self.df.boxplot(column='CLAIM_AMOUNT', by='RISK_LEVEL', ax=ax)
            ax.set_title('Claim Amount by Risk Level', fontsize=14, fontweight='bold')
            ax.set_xlabel('Risk Level')
            ax.set_ylabel('Claim Amount ($)')
            plt.suptitle('')
            visualizations['claim_by_risk'] = self._fig_to_base64(fig)
            plt.close()
        
        # 5. Insurance Type Distribution for Fraud
        if 'INSURANCE_TYPE' in self.df.columns:
            fig, ax = plt.subplots(figsize=(10, 6))
            fraud_by_type = self.df[self.df['FRAUD_PREDICTION'] == 1]['INSURANCE_TYPE'].value_counts()
            ax.barh(fraud_by_type.index, fraud_by_type.values, color='#e74c3c')
            ax.set_title('Fraud Cases by Insurance Type', fontsize=14, fontweight='bold')
            ax.set_xlabel('Number of Fraud Cases')
            ax.set_ylabel('Insurance Type')
            visualizations['fraud_by_type'] = self._fig_to_base64(fig)
            plt.close()
        
        return visualizations
    
    def _fig_to_base64(self, fig):
        """Convert matplotlib figure to base64 string"""
        buffer = BytesIO()
        fig.savefig(buffer, format='png', bbox_inches='tight', dpi=100)
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        return f"data:image/png;base64,{image_base64}"
    
    def calculate_statistics(self):
        """Calculate key statistics"""
        stats = {}
        
        # Basic counts
        stats['total_claims'] = len(self.df)
        stats['fraud_cases'] = self.df['FRAUD_PREDICTION'].sum()
        stats['fraud_rate'] = (stats['fraud_cases'] / stats['total_claims'] * 100)
        
        # Risk levels
        stats['high_risk'] = len(self.df[self.df['RISK_LEVEL'] == 'High'])
        stats['medium_risk'] = len(self.df[self.df['RISK_LEVEL'] == 'Medium'])
        stats['low_risk'] = len(self.df[self.df['RISK_LEVEL'] == 'Low'])
        
        # Financial impact
        if 'CLAIM_AMOUNT' in self.df.columns:
            fraud_claims = self.df[self.df['FRAUD_PREDICTION'] == 1]
            stats['total_claim_amount'] = self.df['CLAIM_AMOUNT'].sum()
            stats['fraud_claim_amount'] = fraud_claims['CLAIM_AMOUNT'].sum()
            stats['avg_fraud_claim'] = fraud_claims['CLAIM_AMOUNT'].mean()
            stats['avg_legit_claim'] = self.df[self.df['FRAUD_PREDICTION'] == 0]['CLAIM_AMOUNT'].mean()
        
        # Probability statistics
        stats['avg_fraud_prob'] = self.df['FRAUD_PROBABILITY'].mean()
        stats['max_fraud_prob'] = self.df['FRAUD_PROBABILITY'].max()
        
        return stats
    
    def get_top_risks(self, n=10):
        """Get top N high-risk claims"""
        top_risks = self.df.nlargest(n, 'FRAUD_PROBABILITY')
        
        columns = ['TRANSACTION_ID', 'CUSTOMER_NAME', 'CLAIM_AMOUNT', 
                  'FRAUD_PROBABILITY', 'RISK_LEVEL']
        columns = [col for col in columns if col in top_risks.columns]
        
        return top_risks[columns]
    
    def generate_html_dashboard(self, output_file='fraud_dashboard.html'):
        """Generate HTML dashboard"""
        print("\nGenerating dashboard...")
        
        # Calculate statistics
        stats = self.calculate_statistics()
        
        # Create visualizations
        visualizations = self.create_visualizations()
        
        # Get top risks
        top_risks = self.get_top_risks()
        
        # Generate HTML
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fraud Detection Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}
        
        .stat-card {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            text-align: center;
            transition: transform 0.3s;
        }}
        
        .stat-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        }}
        
        .stat-value {{
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
            margin: 10px 0;
        }}
        
        .stat-label {{
            color: #666;
            font-size: 1em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .fraud-rate {{
            color: #e74c3c;
        }}
        
        .high-risk {{
            color: #e74c3c;
        }}
        
        .medium-risk {{
            color: #f39c12;
        }}
        
        .low-risk {{
            color: #2ecc71;
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .section {{
            margin-bottom: 40px;
        }}
        
        .section h2 {{
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }}
        
        .viz-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 30px;
            margin-top: 20px;
        }}
        
        .viz-card {{
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        
        .viz-card img {{
            width: 100%;
            height: auto;
            display: block;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
            background: white;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-radius: 10px;
            overflow: hidden;
        }}
        
        th {{
            background: #667eea;
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }}
        
        tr:hover {{
            background: #f8f9fa;
        }}
        
        .footer {{
            background: #333;
            color: white;
            text-align: center;
            padding: 20px;
            margin-top: 40px;
        }}
        
        .alert {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 20px 0;
            border-radius: 5px;
        }}
        
        .alert-danger {{
            background: #f8d7da;
            border-left-color: #dc3545;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 Insurance Fraud Detection Dashboard</h1>
            <p>Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
        </div>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Total Claims</div>
                <div class="stat-value">{stats['total_claims']:,}</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Fraud Detected</div>
                <div class="stat-value fraud-rate">{stats['fraud_cases']:,}</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Fraud Rate</div>
                <div class="stat-value fraud-rate">{stats['fraud_rate']:.2f}%</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">High Risk</div>
                <div class="stat-value high-risk">{stats['high_risk']:,}</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Medium Risk</div>
                <div class="stat-value medium-risk">{stats['medium_risk']:,}</div>
            </div>
            
            <div class="stat-card">
                <div class="stat-label">Low Risk</div>
                <div class="stat-value low-risk">{stats['low_risk']:,}</div>
            </div>
        </div>
        
        {'<div class="content">' if 'total_claim_amount' in stats else ''}
        {'<div class="alert alert-danger">' if 'fraud_claim_amount' in stats and stats['fraud_claim_amount'] > 0 else ''}
        {'<strong>⚠️ Financial Impact:</strong> Potential fraud claims total <strong>${:,.2f}</strong> out of ${:,.2f} total claims ({:.1f}% of total claim value)'.format(stats.get('fraud_claim_amount', 0), stats.get('total_claim_amount', 0), (stats.get('fraud_claim_amount', 0) / stats.get('total_claim_amount', 1) * 100)) if 'fraud_claim_amount' in stats else ''}
        {'</div>' if 'fraud_claim_amount' in stats and stats['fraud_claim_amount'] > 0 else ''}
        {'</div>' if 'total_claim_amount' in stats else ''}
        
        <div class="content">
            <div class="section">
                <h2>📊 Fraud Analysis</h2>
                <div class="viz-grid">
                    <div class="viz-card">
                        <img src="{visualizations.get('fraud_distribution', '')}" alt="Fraud Distribution">
                    </div>
                    <div class="viz-card">
                        <img src="{visualizations.get('risk_distribution', '')}" alt="Risk Distribution">
                    </div>
                    <div class="viz-card">
                        <img src="{visualizations.get('probability_distribution', '')}" alt="Probability Distribution">
                    </div>
                    {f'<div class="viz-card"><img src="{visualizations.get("claim_by_risk", "")}" alt="Claims by Risk"></div>' if 'claim_by_risk' in visualizations else ''}
                    {f'<div class="viz-card"><img src="{visualizations.get("fraud_by_type", "")}" alt="Fraud by Type"></div>' if 'fraud_by_type' in visualizations else ''}
                </div>
            </div>
            
            <div class="section">
                <h2>🚨 Top 10 High-Risk Claims</h2>
                <table>
                    <thead>
                        <tr>
                            {''.join(f'<th>{col}</th>' for col in top_risks.columns)}
                        </tr>
                    </thead>
                    <tbody>
                        {''.join('<tr>' + ''.join(f'<td>{val}</td>' for val in row) + '</tr>' for row in top_risks.values)}
                    </tbody>
                </table>
            </div>
        </div>
        
        <div class="footer">
            <p>Insurance Fraud Detection System v1.0</p>
            <p>Powered by Machine Learning</p>
        </div>
    </div>
</body>
</html>
"""
        
        # Save HTML file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"\nDashboard saved to: {output_file}")
        print(f"Open it in your browser to view the results!")
        
        return output_file

def main():
    import sys
    
    # Get predictions file
    if len(sys.argv) > 1:
        predictions_file = sys.argv[1]
    else:
        # Find the most recent predictions file
        prediction_files = [f for f in os.listdir('.') if f.startswith('fraud_predictions_') and f.endswith('.csv')]
        if prediction_files:
            predictions_file = sorted(prediction_files)[-1]
            print(f"Using most recent predictions file: {predictions_file}")
        else:
            print("No predictions file found. Please run predict.py first.")
            return
    
    # Create dashboard
    dashboard = FraudDashboard(predictions_file)
    dashboard.load_data()
    output_file = dashboard.generate_html_dashboard()
    
    print("\n" + "="*80)
    print("DASHBOARD GENERATED SUCCESSFULLY")
    print("="*80)
    print(f"\nOpen {output_file} in your web browser to view the dashboard")

if __name__ == "__main__":
    main()
