#!/bin/bash

# Crypto Market Analytics - Development Startup Script

echo ""
echo "======================================"
echo "Crypto Market Analytics Application"
echo "======================================"
echo ""

# Start Backend
echo "[1/2] Starting FastAPI Backend..."
echo ""

cd backend

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv and install dependencies
source venv/bin/activate

echo "Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "Backend dependencies installed."
echo ""
echo "Starting server on http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo ""

# Start backend in background
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start Frontend
echo "[2/2] Starting React Frontend..."
echo ""

cd ../frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing npm dependencies..."
    npm install
fi

echo ""
echo "Starting development server on http://localhost:5173"
echo ""

# Start frontend in background
npm run dev &
FRONTEND_PID=$!

cd ..

# Show startup information
echo ""
echo "======================================"
echo "Application started!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo "API Docs: http://localhost:8000/docs"
echo "======================================"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
