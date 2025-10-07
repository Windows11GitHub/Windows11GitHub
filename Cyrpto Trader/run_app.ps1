# PowerShell script to run the Crypto Price Tracker

Write-Host "Starting Crypto Price Tracker..." -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "Python not found"
    }
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python is not installed or not in PATH." -ForegroundColor Red
    Write-Host "Please install Python from https://python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if required packages are installed
Write-Host "Checking required packages..." -ForegroundColor Cyan
try {
    python -c "import streamlit, requests, pandas, plotly" 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "Packages not found"
    }
    Write-Host "✓ All required packages are installed" -ForegroundColor Green
} catch {
    Write-Host "Installing required packages..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "✗ Failed to install packages. Please check your internet connection." -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "✓ Packages installed successfully" -ForegroundColor Green
}

Write-Host ""
Write-Host "🚀 Launching Crypto Price Tracker..." -ForegroundColor Cyan
Write-Host "The app will open in your default browser." -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop the server." -ForegroundColor Yellow
Write-Host ""

# Run the Streamlit app
streamlit run app.py