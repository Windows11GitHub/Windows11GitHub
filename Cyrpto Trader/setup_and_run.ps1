# Quick setup script after Python installation
Write-Host "Crypto Price Tracker - Quick Setup" -ForegroundColor Cyan
Write-Host "=================================" -ForegroundColor Cyan
Write-Host ""

# Test Python installation
Write-Host "Testing Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
    } else {
        throw "Python command failed"
    }
} catch {
    Write-Host "✗ Python not found. Trying 'py' command..." -ForegroundColor Yellow
    try {
        $pythonVersion = py --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
            Write-Host "Note: Use 'py' instead of 'python' on your system" -ForegroundColor Cyan
        } else {
            throw "Neither python nor py commands work"
        }
    } catch {
        Write-Host "✗ Python is not properly installed or not in PATH" -ForegroundColor Red
        Write-Host ""
        Write-Host "Please install Python from: https://python.org/downloads/" -ForegroundColor Yellow
        Write-Host "Make sure to check 'Add Python to PATH' during installation!" -ForegroundColor Yellow
        Read-Host "Press Enter to exit"
        exit 1
    }
}

Write-Host ""
Write-Host "Installing required packages..." -ForegroundColor Yellow

# Try python first, then py
$pythonCmd = "python"
python --version 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    $pythonCmd = "py"
}

& $pythonCmd -m pip install streamlit requests pandas plotly

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ All packages installed successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "🚀 Starting Crypto Price Tracker..." -ForegroundColor Cyan
    Write-Host "The app will open in your browser shortly..." -ForegroundColor Yellow
    Write-Host ""
    
    # Run the app
    & $pythonCmd -m streamlit run app.py
} else {
    Write-Host "✗ Failed to install packages" -ForegroundColor Red
    Write-Host "Please check your internet connection and try again" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
}