# PowerShell Script to Start Integrated Survey Dashboard
Write-Host "Starting Integrated Survey Dashboard..." -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green

# Change to script directory
Set-Location $PSScriptRoot

# Check if virtual environment exists
if (Test-Path ".venv\Scripts\python.exe") {
    Write-Host "Virtual environment found." -ForegroundColor Yellow
    
    # Check if dashboard data exists
    if (Test-Path "dashboard_data.json") {
        Write-Host "Dashboard data found." -ForegroundColor Yellow
    } else {
        Write-Host "Creating sample dashboard data..." -ForegroundColor Yellow
        & ".venv\Scripts\python.exe" -c @"
import pandas as pd
import numpy as np
import json

np.random.seed(42)
n = 100
data = {
    'response_id': range(1, n+1),
    'age': np.random.randint(18, 80, n),
    'gender': np.random.choice(['Male', 'Female', 'Other'], n),
    'satisfaction': np.random.uniform(1, 5, n),
    'recommendation': np.random.uniform(1, 10, n)
}

df = pd.DataFrame(data)

dashboard_data = {
    'dataset': df.to_dict('records'),
    'analysis_results': {
        'sentiment_analysis': {
            'distribution': {'positive': 0.6, 'neutral': 0.25, 'negative': 0.15}
        }
    },
    'summary_stats': {
        'total_responses': len(df),
        'total_questions': len(df.columns),
        'data_quality_score': 8.5
    },
    'filter_options': {
        'categorical': ['gender'],
        'numerical': ['age', 'satisfaction']
    }
}

with open('dashboard_data.json', 'w') as f:
    json.dump(dashboard_data, f, indent=2)

print('Dashboard data created!')
"@
    }
    
    Write-Host ""
    Write-Host "Starting Streamlit dashboard..." -ForegroundColor Green
    Write-Host "Dashboard will be available at: http://localhost:8501" -ForegroundColor Cyan
    Write-Host "Press Ctrl+C to stop the dashboard" -ForegroundColor Yellow
    Write-Host ""
    
    # Start the dashboard
    & ".venv\Scripts\python.exe" -m streamlit run "Insight Generation\survey_dashboard_app.py" --server.port 8501
    
} else {
    Write-Host "ERROR: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run: python -m venv .venv" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
}