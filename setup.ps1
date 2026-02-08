# Agentic AI Survey Data Analytics System - PowerShell Setup Script
# This script sets up the complete environment for the survey analytics system

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host " Agentic AI Survey Data Analytics System" -ForegroundColor Yellow
Write-Host " PowerShell Setup Script" -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
    } else {
        throw "Python not found"
    }
} catch {
    Write-Host "❌ ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.11 or higher from https://python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if we're in the right directory
if (-not (Test-Path "integrated_survey_system.py")) {
    Write-Host "❌ ERROR: Please run this script from the project root directory" -ForegroundColor Red
    Write-Host "Make sure you're in the folder containing integrated_survey_system.py" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Project directory confirmed" -ForegroundColor Green

# Create virtual environment
Write-Host ""
Write-Host "📦 Creating virtual environment..." -ForegroundColor Blue
if (Test-Path ".venv") {
    Write-Host "Virtual environment already exists, skipping creation" -ForegroundColor Yellow
} else {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ ERROR: Failed to create virtual environment" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host ""
Write-Host "🔧 Activating virtual environment..." -ForegroundColor Blue
& ".venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ ERROR: Failed to activate virtual environment" -ForegroundColor Red
    Write-Host "You may need to run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Virtual environment activated" -ForegroundColor Green

# Upgrade pip
Write-Host ""
Write-Host "📦 Upgrading pip..." -ForegroundColor Blue
python -m pip install --upgrade pip --quiet

# Install requirements
Write-Host ""
Write-Host "📦 Installing dependencies..." -ForegroundColor Blue
Write-Host "This may take a few minutes..." -ForegroundColor Yellow
pip install -r requirements_integrated.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ ERROR: Failed to install dependencies" -ForegroundColor Red
    Write-Host "Try running: pip install -r requirements_integrated.txt --no-cache-dir" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Dependencies installed" -ForegroundColor Green

# Download NLTK data
Write-Host ""
Write-Host "📚 Downloading NLTK data..." -ForegroundColor Blue
$nltkResult = python -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('vader_lexicon', quiet=True); nltk.download('stopwords', quiet=True); print('✅ NLTK data downloaded')"
Write-Host $nltkResult -ForegroundColor Green

# Test the installation
Write-Host ""
Write-Host "🧪 Testing installation..." -ForegroundColor Blue
try {
    $testResult = python -c "import pandas, numpy, streamlit, plotly; print('✅ Core packages imported successfully')"
    Write-Host $testResult -ForegroundColor Green
} catch {
    Write-Host "⚠️ WARNING: Some packages may not be installed correctly" -ForegroundColor Yellow
    Write-Host "The system might still work, but some features may be limited" -ForegroundColor Yellow
}

# Create sample output directories
Write-Host ""
Write-Host "📁 Creating output directories..." -ForegroundColor Blue
$directories = @("integrated_outputs", "logs", "reports", "visualizations")
foreach ($dir in $directories) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
}
Write-Host "✅ Output directories created" -ForegroundColor Green

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host " 🎉 Setup Complete!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Your Agentic AI Survey Analytics System is ready to use!" -ForegroundColor Green
Write-Host ""
Write-Host "🚀 Quick Start Options:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Interactive Dashboard (Recommended):" -ForegroundColor White
Write-Host "   python -m streamlit run dynamic_survey_dashboard.py --server.port=8503" -ForegroundColor Gray
Write-Host "   Then visit: http://localhost:8503" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Quick Demo:" -ForegroundColor White
Write-Host "   python quick_integrated_run.py sample_survey_data.csv" -ForegroundColor Gray
Write-Host ""
Write-Host "3. Interactive Launcher:" -ForegroundColor White
Write-Host "   python launcher.py" -ForegroundColor Gray
Write-Host ""
Write-Host "4. Full System:" -ForegroundColor White
Write-Host "   python integrated_survey_system.py --input-files sample_survey_data.csv" -ForegroundColor Gray
Write-Host ""
Write-Host "📖 Documentation:" -ForegroundColor Yellow
Write-Host "   - README.md (Main documentation)" -ForegroundColor Gray
Write-Host "   - HOW_TO_USE.md (Detailed usage guide)" -ForegroundColor Gray
Write-Host "   - PROJECT_STRUCTURE.md (Code organization)" -ForegroundColor Gray
Write-Host ""
Write-Host "🔧 Troubleshooting:" -ForegroundColor Yellow
Write-Host "   - Check logs/ directory for error details" -ForegroundColor Gray
Write-Host "   - Use quick_integrated_run.py for lightweight testing" -ForegroundColor Gray
Write-Host "   - Visit http://localhost:8503 for the dashboard" -ForegroundColor Gray
Write-Host ""

# Ask user what to do next
Write-Host ""
Write-Host "What would you like to do next?" -ForegroundColor Yellow
Write-Host "[1] Start Interactive Dashboard" -ForegroundColor White
Write-Host "[2] Run Quick Demo" -ForegroundColor White
Write-Host "[3] Open Interactive Launcher" -ForegroundColor White
Write-Host "[Q] Quit" -ForegroundColor White
Write-Host ""
$choice = Read-Host "Enter your choice (1/2/3/Q)"

switch ($choice.ToUpper()) {
    "1" {
        Write-Host ""
        Write-Host "🌐 Starting Interactive Dashboard..." -ForegroundColor Blue
        Write-Host "Visit http://localhost:8503 in your browser" -ForegroundColor Yellow
        Write-Host "Press Ctrl+C to stop the dashboard" -ForegroundColor Yellow
        Write-Host ""
        python -m streamlit run dynamic_survey_dashboard.py --server.port=8503
    }
    "2" {
        Write-Host ""
        Write-Host "🚀 Running Quick Demo..." -ForegroundColor Blue
        python quick_integrated_run.py sample_survey_data.csv
        Write-Host ""
        Write-Host "Demo complete! Check the generated files." -ForegroundColor Green
        Read-Host "Press Enter to continue"
    }
    "3" {
        Write-Host ""
        Write-Host "🎮 Starting Interactive Launcher..." -ForegroundColor Blue
        python launcher.py
    }
    default {
        Write-Host ""
        Write-Host "Thank you for using Agentic AI Survey Analytics System!" -ForegroundColor Green
        Write-Host "Remember to activate the virtual environment before future use:" -ForegroundColor Yellow
        Write-Host "   .venv\Scripts\Activate.ps1" -ForegroundColor Gray
        Write-Host ""
    }
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Setup script completed successfully!" -ForegroundColor Green
Write-Host "Virtual environment is still active in this session." -ForegroundColor Yellow
Write-Host "================================================" -ForegroundColor Cyan
Read-Host "Press Enter to exit"