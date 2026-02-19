#!/bin/bash

echo "Starting Full-Stack Todo Application..."

# Start the backend in the background
echo "Starting backend server..."
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# Return to root directory
cd ..

# Start the frontend
echo "Starting frontend server..."
cd frontend
npm install
npm run dev &

# Store frontend PID
FRONTEND_PID=$!

# Function to handle cleanup on exit
cleanup() {
    echo "Shutting down services..."
    kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
    exit 0
}

# Trap SIGINT and SIGTERM
trap cleanup SIGINT SIGTERM

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
