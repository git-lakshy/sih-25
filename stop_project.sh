#!/bin/bash

# Vayu Mitra Stop Script
echo "🛑 Stopping Vayu Mitra - AI-Powered Clean Air Intelligence"
echo "========================================================"

# Stop all Python processes (Backend API)
echo "🔄 Stopping Backend API..."
pkill -f "python.*start_server\|python.*uvicorn\|uvicorn.*app" 2>/dev/null || true

# Stop all Node.js processes (React Dashboard)
echo "🔄 Stopping React Dashboard..."
pkill -f "npm.*start\|react-scripts\|node.*react" 2>/dev/null || true

# Stop all Flutter processes
echo "🔄 Stopping Flutter App..."
pkill -f "flutter.*run\|dart.*flutter" 2>/dev/null || true

# Stop any remaining processes on our ports
echo "🔄 Stopping processes on ports 8000 and 3000..."
lsof -ti:8000 | xargs kill -9 2>/dev/null || true
lsof -ti:3000 | xargs kill -9 2>/dev/null || true

# Wait a moment for processes to stop
sleep 2

# Verify everything is stopped
echo ""
echo "✅ Vayu Mitra has been stopped!"
echo ""
echo "📊 Status Check:"
echo "  • Backend API (port 8000): $(lsof -ti:8000 > /dev/null 2>&1 && echo 'Still running' || echo 'Stopped')"
echo "  • React Dashboard (port 3000): $(lsof -ti:3000 > /dev/null 2>&1 && echo 'Still running' || echo 'Stopped')"
echo "  • Flutter processes: $(pgrep -f flutter > /dev/null 2>&1 && echo 'Still running' || echo 'Stopped')"
echo ""
echo "🚀 To restart: ./quick_start.sh or ./start_mvp.sh"
