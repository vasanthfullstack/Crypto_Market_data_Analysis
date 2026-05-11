@echo off
REM Crypto Market Analytics - Development Startup Script

echo.
echo ======================================
echo Crypto Market Analytics Application
echo ======================================
echo.

REM Start Backend
echo [1/2] Starting FastAPI Backend...
echo.

cd backend

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv and install dependencies
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -q -r requirements.txt

echo.
echo Backend dependencies installed.
echo.
echo Starting server on http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.

start cmd /k "uvicorn app.main:app --reload --port 8000"

REM Wait a moment for backend to start
timeout /t 3 /nobreak

REM Start Frontend
echo [2/2] Starting React Frontend...
echo.

cd ..\frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing npm dependencies...
    npm install
)

echo.
echo Starting development server on http://localhost:5173
echo.

start cmd /k "npm run dev"

REM Back to root
cd ..

echo.
echo ======================================
echo Application started!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:5173
echo API Docs: http://localhost:8000/docs
echo ======================================
echo.
echo Press Ctrl+C in each terminal to stop
echo.
pause
