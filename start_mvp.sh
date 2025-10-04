#!/bin/bash

# Vayu Mitra MVP Startup Script
# Smart India Hackathon 2025

echo "🌪️  VAYU MITRA - AI-Powered Clean Air Intelligence"
echo "=================================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if we're in the right directory
if [ ! -f "app/main.py" ]; then
    print_error "Please run this script from the vayu-mitra directory"
    exit 1
fi

print_status "Starting Vayu Mitra MVP Components..."

# 1. Start Backend API
print_status "Starting FastAPI Backend..."
cd /home/jizzlord/Desktop/SIH/vayu-mitra

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    print_warning "Virtual environment not found. Creating one..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
print_status "Installing Python dependencies..."
pip install -r requirements.txt

# Start backend in background
print_status "Starting FastAPI server on port 8000..."
python start_server.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 5

# Check if backend is running
if curl -s http://localhost:8000/health > /dev/null; then
    print_success "Backend API is running on http://localhost:8000"
else
    print_error "Failed to start backend API"
    exit 1
fi

# 2. Start React Dashboard
print_status "Starting React Dashboard..."
cd nivaran-dashboard

# Install dependencies if needed
if [ ! -d "node_modules" ]; then
    print_status "Installing React dependencies..."
    npm install
fi

# Start React app in background
print_status "Starting React dashboard on port 3000..."
npm start &
REACT_PID=$!

# Wait for React to start
sleep 10

# Check if React is running
if curl -s http://localhost:3000 > /dev/null; then
    print_success "React Dashboard is running on http://localhost:3000"
else
    print_warning "React Dashboard may still be starting..."
fi

# 3. Prepare Flutter App
print_status "Preparing Flutter Mobile App..."
cd ../vayu_mitra_app

# Get Flutter dependencies
export PATH="$PATH:/home/jizzlord/Desktop/SIH/flutter/bin"
flutter pub get

print_success "Flutter app dependencies installed"

# 4. Display Status
echo ""
echo "=================================================="
print_success "Vayu Mitra MVP is now running!"
echo ""
echo "📊 Components Status:"
echo "  ✅ Backend API: http://localhost:8000"
echo "  ✅ API Docs: http://localhost:8000/docs"
echo "  ✅ React Dashboard: http://localhost:3000"
echo "  ✅ Flutter App: Ready to run"
echo ""
echo "🚀 Quick Start Commands:"
echo "  • View Dashboard: open http://localhost:3000"
echo "  • API Documentation: open http://localhost:8000/docs"
echo "  • Run Flutter App: cd vayu_mitra_app && flutter run"
echo ""
echo "📱 Flutter App Features:"
echo "  • Multilingual Support (English/Hindi)"
echo "  • Real-time AQI Display"
echo "  • Pollution Source Analysis"
echo "  • 24-hour Forecast"
echo "  • Pollution Reporting"
echo "  • Health Recommendations"
echo ""
echo "🛑 To stop all services:"
echo "  • Press Ctrl+C or run: pkill -f 'python start_server.py' && pkill -f 'npm start'"
echo ""

# Keep script running
print_status "Press Ctrl+C to stop all services..."
wait

