@echo off
echo ========================================
echo   Fraud Detection System - Modern UI
echo ========================================
echo.

echo Checking dependencies...
python -c "import plotly" 2>nul
if errorlevel 1 (
    echo Installing plotly...
    pip install plotly
)

echo.
echo Starting modern UI...
echo.
echo Navigate to: http://localhost:8501
echo.
echo Press Ctrl+C to stop
echo.

streamlit run app_modern.py
