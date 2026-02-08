@echo off
REM Agentic AI Survey Data Analytics System - Quick Setup Script
REM This script sets up the complete environment for the survey analytics system

echo.
echo ================================================
echo  Agentic AI Survey Data Analytics System
echo  Quick Setup Script
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
python --version

REM Check if we're in the right directory
if not exist "integrated_survey_system.py" (
    echo ERROR: Please run this script from the project root directory
    echo Make sure you're in the folder containing integrated_survey_system.py
    pause
    exit /b 1
)

echo ✅ Project directory confirmed

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
if exist ".venv" (
    echo Virtual environment already exists, skipping creation
) else (
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created
)

REM Activate virtual environment
echo.
echo 🔧 Activating virtual environment...
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo ✅ Virtual environment activated

REM Upgrade pip
echo.
echo 📦 Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo.
echo 📦 Installing dependencies...
echo This may take a few minutes...
pip install -r requirements_integrated.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    echo Try running: pip install -r requirements_integrated.txt --no-cache-dir
    pause
    exit /b 1
)

echo ✅ Dependencies installed

REM Download NLTK data
echo.
echo 📚 Downloading NLTK data...
python -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('vader_lexicon', quiet=True); nltk.download('stopwords', quiet=True); print('✅ NLTK data downloaded')"

REM Test the installation
echo.
echo 🧪 Testing installation...
python -c "import pandas, numpy, streamlit, plotly; print('✅ Core packages imported successfully')"
if %errorlevel% neq 0 (
    echo WARNING: Some packages may not be installed correctly
    echo The system might still work, but some features may be limited
)

REM Create sample output directories
echo.
echo 📁 Creating output directories...
if not exist "integrated_outputs" mkdir integrated_outputs
if not exist "logs" mkdir logs
if not exist "reports" mkdir reports
if not exist "visualizations" mkdir visualizations

echo ✅ Output directories created

echo.
echo ================================================
echo  🎉 Setup Complete!
echo ================================================
echo.
echo Your Agentic AI Survey Analytics System is ready to use!
echo.
echo 🚀 Quick Start Options:
echo.
echo 1. Interactive Dashboard (Recommended):
echo    python -m streamlit run dynamic_survey_dashboard.py --server.port=8503
echo    Then visit: http://localhost:8503
echo.
echo 2. Quick Demo:
echo    python quick_integrated_run.py sample_survey_data.csv
echo.
echo 3. Interactive Launcher:
echo    python launcher.py
echo.
echo 4. Full System:
echo    python integrated_survey_system.py --input-files sample_survey_data.csv
echo.
echo 📖 Documentation:
echo    - README.md (Main documentation)
echo    - HOW_TO_USE.md (Detailed usage guide)
echo    - PROJECT_STRUCTURE.md (Code organization)
echo.
echo 🔧 Troubleshooting:
echo    - Check logs/ directory for error details
echo    - Use quick_integrated_run.py for lightweight testing
echo    - Visit http://localhost:8503 for the dashboard
echo.

REM Ask user what to do next
echo.
choice /C 123Q /M "What would you like to do next? [1]Dashboard [2]Quick Demo [3]Launcher [Q]Quit"

if %errorlevel%==1 (
    echo.
    echo 🌐 Starting Interactive Dashboard...
    echo Visit http://localhost:8503 in your browser
    echo Press Ctrl+C to stop the dashboard
    echo.
    python -m streamlit run dynamic_survey_dashboard.py --server.port=8503
)

if %errorlevel%==2 (
    echo.
    echo 🚀 Running Quick Demo...
    python quick_integrated_run.py sample_survey_data.csv
    echo.
    echo Demo complete! Check the generated files.
    pause
)

if %errorlevel%==3 (
    echo.
    echo 🎮 Starting Interactive Launcher...
    python launcher.py
)

if %errorlevel%==4 (
    echo.
    echo Thank you for using Agentic AI Survey Analytics System!
    echo Remember to activate the virtual environment before future use:
    echo   .venv\Scripts\activate
    echo.
)

echo.
echo ================================================
echo Setup script completed successfully!
echo Virtual environment is still active in this session.
echo ================================================
pause