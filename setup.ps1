# Setup script for SentinelAI (Windows)

Write-Host "================================" -ForegroundColor Green
Write-Host "SentinelAI Setup Script" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

# Check Python
Write-Host "Checking Python installation..." -ForegroundColor Yellow
python --version

# Check Node.js
Write-Host "Checking Node.js installation..." -ForegroundColor Yellow
node --version

# Check PostgreSQL
Write-Host "Checking PostgreSQL installation..." -ForegroundColor Yellow
psql --version

# Setup Backend
Write-Host "Setting up backend..." -ForegroundColor Yellow
Set-Location backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
& ".\venv\Scripts\Activate.ps1"

# Install dependencies
pip install -r requirements.txt

# Create models directory
New-Item -Type Directory -Path "models" -ErrorAction SilentlyContinue

# Train ML models
Write-Host "Training ML models..." -ForegroundColor Yellow
Set-Location ..
python ml_models\train_models.py

Set-Location backend

Write-Host "Backend setup complete!" -ForegroundColor Green

# Setup Frontend
Write-Host "Setting up frontend..." -ForegroundColor Yellow
Set-Location ..\frontend

npm install

Write-Host "Frontend setup complete!" -ForegroundColor Green

Write-Host ""
Write-Host "================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green
Write-Host ""
Write-Host "To start the application:"
Write-Host ""
Write-Host "1. Start PostgreSQL (ensure it's running)"
Write-Host "2. In one terminal (backend):"
Write-Host "   cd backend"
Write-Host "   .\venv\Scripts\Activate.ps1"
Write-Host "   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
Write-Host ""
Write-Host "3. In another terminal (frontend):"
Write-Host "   cd frontend"
Write-Host "   npm run dev"
Write-Host ""
Write-Host "Then open: http://localhost:3000"
Write-Host ""
