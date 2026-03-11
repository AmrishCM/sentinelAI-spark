#!/bin/bash
# SentinelAI start script

echo "Starting SentinelAI..."

# Check PostgreSQL
echo "Checking PostgreSQL..."
pg_isready -h localhost || { echo "PostgreSQL not running"; exit 1; }

# Start backend in background
echo "Starting backend..."
cd backend
source venv/bin/activate 2>/dev/null || source venv/Scripts/activate
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Start frontend in background
echo "Starting frontend..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo ""
echo "================================"
echo "SentinelAI Started"
echo "================================"
echo ""
echo "Backend (PID $BACKEND_PID): http://localhost:8000"
echo "Frontend (PID $FRONTEND_PID): http://localhost:3000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for signals
wait

# Cleanup on exit
kill $BACKEND_PID 2>/dev/null
kill $FRONTEND_PID 2>/dev/null
