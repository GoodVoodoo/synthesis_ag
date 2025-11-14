# Setup script for Simple Audio Synthesis Service (PowerShell)

Write-Host "🎤 Simple Audio Synthesis Service - Setup" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "📋 Checking Python version..." -ForegroundColor Yellow
python --version

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Python not found. Please install Python 3.11 or higher." -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host ""
Write-Host "🔧 Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Failed to create virtual environment." -ForegroundColor Red
    exit 1
}

Write-Host "✅ Virtual environment created." -ForegroundColor Green

# Activate virtual environment
Write-Host ""
Write-Host "🔌 Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Install dependencies
Write-Host ""
Write-Host "📦 Installing dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip
pip install -e .

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Failed to install dependencies." -ForegroundColor Red
    exit 1
}

# Create config file if it doesn't exist
Write-Host ""
if (-not (Test-Path "config.ini")) {
    Write-Host "📝 Creating config.ini from example..." -ForegroundColor Yellow
    Copy-Item "config.ini.example" "config.ini"
    Write-Host "⚠️  Please edit config.ini and add your credentials!" -ForegroundColor Yellow
} else {
    Write-Host "ℹ️  config.ini already exists, skipping..." -ForegroundColor Cyan
}

Write-Host ""
Write-Host "✅ Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "📖 Next steps:" -ForegroundColor Cyan
Write-Host "   1. Edit config.ini and add your Audiogram credentials"
Write-Host "   2. Activate the virtual environment:"
Write-Host "      .\venv\Scripts\Activate.ps1"
Write-Host "   3. Run a test synthesis:"
Write-Host "      python synthesize.py 'Привет!' test.wav --voice gandzhaev --config config.ini"
Write-Host ""
Write-Host "📚 For more information, see README.md" -ForegroundColor Cyan
Write-Host ""



