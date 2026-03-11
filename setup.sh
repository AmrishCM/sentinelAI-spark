#!/bin/bash
# Setup script for SentinelAI

echo "================================"
echo "SentinelAI Setup Script"
echo "================================"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python
echo -e "${YELLOW}Checking Python installation...${NC}"
python --version || { echo "Python 3.8+ required"; exit 1; }

# Check Node.js
echo -e "${YELLOW}Checking Node.js installation...${NC}"
node --version || { echo "Node.js 16+ required"; exit 1; }

# Check PostgreSQL
echo -e "${YELLOW}Checking PostgreSQL connection...${NC}"
psql --version || { echo "PostgreSQL required"; exit 1; }

# Setup Backend
echo -e "${YELLOW}Setting up backend...${NC}"
cd backend

# Create virtual environment
python -m venv venv
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
else
    source venv/Scripts/activate
fi

# Install dependencies
pip install -r requirements.txt

# Create models directory
mkdir -p models

# Train ML models
echo -e "${YELLOW}Training ML models...${NC}"
cd ..
python ml_models/train_models.py

cd backend

echo -e "${GREEN}Backend setup complete!${NC}"

# Setup Frontend
echo -e "${YELLOW}Setting up frontend...${NC}"
cd ../frontend

npm install

echo -e "${GREEN}Frontend setup complete!${NC}"

echo ""
echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}Setup Complete!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo "To start the application:"
echo ""
echo "1. Start PostgreSQL"
echo "2. In one terminal (backend):"
echo "   cd backend"
echo "   source venv/bin/activate  # or venv\\Scripts\\activate on Windows"
echo "   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "3. In another terminal (frontend):"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "Then open: http://localhost:3000"
echo ""
