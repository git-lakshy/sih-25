#!/usr/bin/env python3
"""
Startup script for Vayu Mitra API
Initializes database and starts the FastAPI server
"""

import uvicorn
import sys
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Add the app directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from database import SessionLocal, engine
import models
import mock_engine

def initialize_database():
    """Initialize database with tables and mock data"""
    print("🚀 Initializing Vayu Mitra Database...")
    
    # Create all tables
    models.Base.metadata.create_all(bind=engine)
    print("✅ Database tables created")
    
    # Initialize with mock data
    db = SessionLocal()
    try:
        # Clear existing data
        db.query(models.AQI).delete()
        db.query(models.Forecast).delete()
        db.query(models.PollutionSource).delete()
        db.commit()
        
        # Generate mock data
        print("📊 Generating mock data...")
        mock_engine.generate_mock_aqi(db, hours_back=48)
        mock_engine.generate_mock_forecast(db)
        mock_engine.generate_mock_sources(db)
        
        print("✅ Mock data generated successfully")
        
        # Verify data
        aqi_count = db.query(models.AQI).count()
        forecast_count = db.query(models.Forecast).count()
        sources_count = db.query(models.PollutionSource).count()
        
        print(f"📈 Data Summary:")
        print(f"   - AQI Records: {aqi_count}")
        print(f"   - Forecast Records: {forecast_count}")
        print(f"   - Source Records: {sources_count}")
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        return False
    finally:
        db.close()
    
    return True

def start_server():
    """Start the FastAPI server"""
    print("🌪️  Starting Vayu Mitra API Server...")
    print("📍 API Documentation: http://localhost:8000/docs")
    print("🔗 Health Check: http://localhost:8000/health")
    print("📱 Dashboard: http://localhost:3000")
    print("=" * 50)
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    print("🌪️  VAYU MITRA - AI-Powered Clean Air Intelligence")
    print("=" * 50)
    
    # Initialize database
    if initialize_database():
        # Start server
        start_server()
    else:
        print("❌ Failed to initialize database. Exiting...")
        sys.exit(1)
