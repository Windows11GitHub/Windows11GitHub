@echo off
echo Starting Crypto Price Tracker...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH.
    echo Please install Python from https://python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import streamlit, requests, pandas, plotly" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Failed to install packages. Please check your internet connection.
        pause
        exit /b 1
    )
)

echo Launching Crypto Price Tracker...
echo The app will open in your default browser.
echo Press Ctrl+C to stop the server.
echo.

streamlit run app.py

pause