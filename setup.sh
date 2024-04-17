#!/bin/bash
# SudokuAI Setup Script

set -e

echo "🤖 SudokuAI Setup"
echo "=================="
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check Python version
echo "📋 Checking Python version..."
python3 --version
echo ""

# Check Node version
echo "📋 Checking Node.js version..."
node --version
echo ""

# Backend setup
echo "${BLUE}🔧 Setting up backend...${NC}"
echo ""

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "${BLUE}🏗️  Building C++ solver extension...${NC}"
cd api
chmod +x build.sh
./build.sh
cd ..

echo ""
echo "${GREEN}✅ Backend setup complete!${NC}"
echo ""

# Frontend setup
echo "${BLUE}🎨 Setting up frontend...${NC}"
echo ""

cd web

echo "Installing npm dependencies..."
npm install

echo ""
echo "${GREEN}✅ Frontend setup complete!${NC}"
echo ""

cd ..

echo ""
echo "════════════════════════════════════════"
echo "${GREEN}🎉 Setup Complete!${NC}"
echo "════════════════════════════════════════"
echo ""
echo "To start the backend:"
echo "  ${BLUE}source venv/bin/activate${NC}"
echo "  ${BLUE}cd api && python main.py${NC}"
echo ""
echo "To start the frontend:"
echo "  ${BLUE}cd web && npm run dev${NC}"
echo ""
echo "Then open: ${BLUE}http://localhost:5173${NC}"
echo ""
echo "API docs: ${BLUE}http://localhost:8000/docs${NC}"
echo ""
