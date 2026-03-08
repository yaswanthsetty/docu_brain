# Docu-Brain Frontend Launcher
# Automatically installs dependencies and starts the Next.js development server

$ErrorActionPreference = "Stop"

Write-Host "🧠 Docu-Brain Frontend Launcher" -ForegroundColor Cyan
Write-Host "================================`n" -ForegroundColor Cyan

# Check if Node.js is installed
try {
    $nodeVersion = node --version
    Write-Host "✅ Node.js detected: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Node.js is not installed!" -ForegroundColor Red
    Write-Host "Please install Node.js from https://nodejs.org/" -ForegroundColor Yellow
    exit 1
}

# Check if npm is installed
try {
    $npmVersion = npm --version
    Write-Host "✅ npm detected: v$npmVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ npm is not installed!" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Navigate to frontend directory
$frontendPath = Join-Path $PSScriptRoot "frontend"
if (-not (Test-Path $frontendPath)) {
    Write-Host "❌ Frontend directory not found at: $frontendPath" -ForegroundColor Red
    exit 1
}

Set-Location -Path $frontendPath
Write-Host "📁 Working directory: $frontendPath`n" -ForegroundColor Cyan

# Check if node_modules exists
if (-not (Test-Path "node_modules")) {
    Write-Host "📦 Installing dependencies (first time)..." -ForegroundColor Yellow
    npm install
    if ($LASTEXITCODE -ne 0) {
        Write-Host "`n❌ Dependency installation failed!" -ForegroundColor Red
        exit 1
    }
    Write-Host "✅ Dependencies installed successfully`n" -ForegroundColor Green
} else {
    Write-Host "✅ Dependencies already installed`n" -ForegroundColor Green
}

# Check if backend is running
Write-Host "🔍 Checking backend status..." -ForegroundColor Cyan
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -TimeoutSec 3 -UseBasicParsing -ErrorAction SilentlyContinue
    if ($response.StatusCode -eq 200) {
        Write-Host "✅ Backend is running on port 8000`n" -ForegroundColor Green
    }
} catch {
    Write-Host "⚠️  Backend is not responding on port 8000" -ForegroundColor Yellow
    Write-Host "Make sure to start Docker services: docker-compose up -d`n" -ForegroundColor Yellow
}

# Start the development server
Write-Host "🚀 Starting Next.js development server..." -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

npm run dev

# If we get here, the server was stopped
Write-Host "`n👋 Frontend server stopped" -ForegroundColor Yellow
