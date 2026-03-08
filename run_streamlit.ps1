# Docu-Brain Streamlit Launcher
Write-Host "🧠 Starting Docu-Brain Streamlit UI..." -ForegroundColor Cyan

# Check if virtual environment exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "✓ Activating virtual environment..." -ForegroundColor Green
    & .\venv\Scripts\Activate.ps1
} else {
    Write-Host "⚠ Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    & .\venv\Scripts\Activate.ps1
}

# Install requirements
Write-Host "✓ Installing Streamlit dependencies..." -ForegroundColor Green
pip install -q -r streamlit_requirements.txt

# Check if backend is running
Write-Host "✓ Checking backend status..." -ForegroundColor Green
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -TimeoutSec 2 -ErrorAction Stop
    Write-Host "✓ Backend is running!" -ForegroundColor Green
} catch {
    Write-Host "⚠ Backend not detected. Starting Docker services..." -ForegroundColor Yellow
    docker-compose up -d
    Write-Host "⏳ Waiting for services to be ready..." -ForegroundColor Yellow
    Start-Sleep -Seconds 15
}

# Launch Streamlit
Write-Host "`n🚀 Launching Streamlit UI at http://localhost:8501" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop`n" -ForegroundColor Yellow
streamlit run streamlit_app.py
