@echo off
echo Starting Integrated Survey Dashboard...
echo =====================================

:: Activate virtual environment and run dashboard
cd /d "%~dp0"
call .venv\Scripts\activate.bat
echo Virtual environment activated.

echo Starting Streamlit dashboard...
echo Dashboard will be available at: http://localhost:8501
echo Press Ctrl+C to stop the dashboard

".venv\Scripts\python.exe" -m streamlit run "Insight Generation\survey_dashboard_app.py" --server.port 8501

pause