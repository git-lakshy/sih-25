#!/bin/bash

# Vayu Mitra Project Management Script
# Smart India Hackathon 2025

PROJECT_DIR="/home/jizzlord/Desktop/SIH/vayu-mitra"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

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

show_help() {
    echo "🌪️  Vayu Mitra Project Manager"
    echo "=============================="
    echo ""
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  start     Start all services (backend + dashboard)"
    echo "  stop      Stop all services"
    echo "  restart   Restart all services"
    echo "  status    Show current status"
    echo "  mobile    Start Flutter mobile app"
    echo "  logs      Show service logs"
    echo "  help      Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 start     # Start everything"
    echo "  $0 stop      # Stop everything"
    echo "  $0 status    # Check what's running"
    echo "  $0 mobile    # Run Flutter app"
}

start_services() {
    print_status "Starting Vayu Mitra services..."
    
    # Kill any existing processes first
    pkill -f "python.*start_server\|python.*uvicorn\|uvicorn.*app\|npm.*start\|react-scripts" 2>/dev/null || true
    sleep 2
    
    # Start Backend API
    print_status "Starting Backend API..."
    cd $PROJECT_DIR
    source venv/bin/activate
    python -c "import sys; sys.path.append('app'); from app.main import app; import uvicorn; uvicorn.run(app, host='0.0.0.0', port=8000)" &
    BACKEND_PID=$!
    
    # Wait for backend to start
    sleep 5
    
    # Initialize data
    print_status "Initializing mock data..."
    curl -X POST http://localhost:8000/init-data > /dev/null 2>&1
    
    # Start React Dashboard
    print_status "Starting React Dashboard..."
    cd $PROJECT_DIR/nivaran-dashboard
    npm start &
    REACT_PID=$!
    
    # Wait for React to start
    sleep 10
    
    print_success "All services started!"
    echo ""
    echo "📊 Access Points:"
    echo "  • Dashboard: http://localhost:3000"
    echo "  • API Docs: http://localhost:8000/docs"
    echo "  • Health Check: http://localhost:8000/health"
    echo ""
    echo "📱 Flutter Mobile App:"
    echo "  $0 mobile"
}

stop_services() {
    print_status "Stopping Vayu Mitra services..."
    
    # Stop all processes
    pkill -f "python.*start_server\|python.*uvicorn\|uvicorn.*app" 2>/dev/null || true
    pkill -f "npm.*start\|react-scripts\|node.*react" 2>/dev/null || true
    pkill -f "flutter.*run\|dart.*flutter" 2>/dev/null || true
    
    # Stop processes on our ports
    lsof -ti:8000 | xargs kill -9 2>/dev/null || true
    lsof -ti:3000 | xargs kill -9 2>/dev/null || true
    
    sleep 2
    
    print_success "All services stopped!"
}

show_status() {
    echo "🌪️  Vayu Mitra - Service Status"
    echo "==============================="
    echo ""
    
    # Check Backend API
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        print_success "Backend API: Running (http://localhost:8000)"
    else
        print_warning "Backend API: Stopped"
    fi
    
    # Check React Dashboard
    if curl -s http://localhost:3000 > /dev/null 2>&1; then
        print_success "React Dashboard: Running (http://localhost:3000)"
    else
        print_warning "React Dashboard: Stopped"
    fi
    
    # Check Flutter
    if pgrep -f flutter > /dev/null 2>&1; then
        print_success "Flutter App: Running"
    else
        print_warning "Flutter App: Stopped"
    fi
    
    echo ""
    echo "📊 Port Status:"
    echo "  • Port 8000: $(lsof -ti:8000 > /dev/null 2>&1 && echo 'In use' || echo 'Free')"
    echo "  • Port 3000: $(lsof -ti:3000 > /dev/null 2>&1 && echo 'In use' || echo 'Free')"
}

start_mobile() {
    print_status "Starting Flutter Mobile App..."
    cd $PROJECT_DIR/vayu_mitra_app
    export PATH="$PATH:/home/jizzlord/Desktop/SIH/flutter/bin"
    
    # Check if Flutter is available
    if ! command -v flutter &> /dev/null; then
        print_error "Flutter not found. Please check Flutter installation."
        exit 1
    fi
    
    # Get dependencies
    flutter pub get
    
    # Run the app
    flutter run
}

show_logs() {
    echo "🌪️  Vayu Mitra - Service Logs"
    echo "============================="
    echo ""
    echo "Backend API logs:"
    echo "----------------"
    ps aux | grep -E "python.*uvicorn|uvicorn.*app" | grep -v grep || echo "Backend not running"
    echo ""
    echo "React Dashboard logs:"
    echo "--------------------"
    ps aux | grep -E "npm.*start|react-scripts" | grep -v grep || echo "React not running"
    echo ""
    echo "Flutter App logs:"
    echo "----------------"
    ps aux | grep -E "flutter.*run|dart.*flutter" | grep -v grep || echo "Flutter not running"
}

# Main script logic
case "$1" in
    start)
        start_services
        ;;
    stop)
        stop_services
        ;;
    restart)
        stop_services
        sleep 3
        start_services
        ;;
    status)
        show_status
        ;;
    mobile)
        start_mobile
        ;;
    logs)
        show_logs
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        print_error "Unknown command: $1"
        echo ""
        show_help
        exit 1
        ;;
esac
