#!/bin/bash

# Vayu Mitra Quick Start Script
echo "🌪️  Starting Vayu Mitra - AI-Powered Clean Air Intelligence"
echo "=========================================================="

# Kill any existing processes
pkill -f "python\|uvicorn\|npm\|flutter" 2>/dev/null || true
sleep 2

# Start Backend API
echo "🚀 Starting Backend API..."
cd /home/jizzlord/Desktop/SIH/vayu-mitra
source venv/bin/activate
python -c "import sys; sys.path.append('app'); from app.main import app; import uvicorn; uvicorn.run(app, host='0.0.0.0', port=8000)" &
BACKEND_PID=$!

# Wait for backend to start
sleep 5

# Initialize data
echo "📊 Initializing mock data..."
curl -X POST http://localhost:8000/init-data > /dev/null 2>&1

# Start React Dashboard
echo "📱 Starting React Dashboard..."
cd /home/jizzlord/Desktop/SIH/vayu-mitra/nivaran-dashboard
npm start &
REACT_PID=$!

# Wait for React to start
sleep 10

# Display status
echo ""
echo "✅ Vayu Mitra is now running!"
echo ""
echo "📊 Access Points:"
echo "  • Dashboard: http://localhost:3000"
echo "  • API Docs: http://localhost:8000/docs"
echo "  • Health Check: http://localhost:8000/health"
echo ""
echo "📱 Flutter Mobile App:"
echo "  cd vayu_mitra_app && flutter run"
echo ""
echo "🛑 To stop: Press Ctrl+C or run 'pkill -f python'"

# Keep running
wait
