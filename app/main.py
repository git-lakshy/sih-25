from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List
import logging

from database import SessionLocal, engine
import models
import schemas
import mock_engine

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Vayu Mitra API",
    description="AI-Driven Pollution Solution for Delhi-NCR",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Vayu Mitra API",
        "modules": {
            "MOOL": "Pollution Source Identification",
            "DRISTI": "AQI Forecasting Engine", 
            "Vayu Mitra": "Citizen Mobile App",
            "NIVARAN": "Policy Dashboard"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Vayu Mitra API"}

# Helper function
def generate_health_advice(aqi: int) -> str:
    if aqi <= 50:
        return "Air quality is good. Perfect for outdoor activities."
    elif aqi <= 100:
        return "Air quality is moderate. Acceptable for most people."
    elif aqi <= 150:
        return "Unhealthy for sensitive groups. Reduce prolonged outdoor exertion."
    elif aqi <= 200:
        return "Unhealthy. Everyone may experience health effects."
    elif aqi <= 300:
        return "Very unhealthy. Avoid outdoor activities."
    else:
        return "Hazardous. Health warning of emergency conditions."

# AQI Endpoints
@app.get("/aqi/current/{location}", response_model=schemas.AQIResponse)
def get_current_aqi(location: str, db: Session = Depends(get_db)):
    """Get current AQI for a specific location"""
    aqi_data = db.query(models.AQI).filter(
        models.AQI.location == location
    ).order_by(desc(models.AQI.timestamp)).first()
    
    if not aqi_data:
        raise HTTPException(status_code=404, detail="Location not found")
    
    # Generate health advice based on AQI
    health_advice = generate_health_advice(aqi_data.aqi)
    
    return {
        "current_aqi": aqi_data,
        "health_advice": health_advice
    }

@app.get("/aqi/forecast/{location}", response_model=schemas.ForecastResponse)
def get_forecast(location: str, db: Session = Depends(get_db)):
    """Get AQI forecast for a location"""
    forecast = db.query(models.Forecast).filter(
        models.Forecast.location == location
    ).order_by(desc(models.Forecast.timestamp)).first()
    
    if not forecast:
        raise HTTPException(status_code=404, detail="Forecast not found")
    
    return {
        "location": location,
        "forecasts": forecast.forecast_data
    }

@app.get("/sources/{location}", response_model=schemas.SourceResponse)
def get_pollution_sources(location: str, db: Session = Depends(get_db)):
    """Get pollution source breakdown for a location"""
    sources = db.query(models.PollutionSource).filter(
        models.PollutionSource.location == location
    ).order_by(desc(models.PollutionSource.timestamp)).first()
    
    if not sources:
        raise HTTPException(status_code=404, detail="Source data not found")
    
    dominant_source = max(sources.source_breakdown.items(), key=lambda x: x[1])[0]
    
    return {
        "location": location,
        "sources": sources.source_breakdown,
        "dominant_source": dominant_source
    }

@app.get("/locations")
def get_available_locations(db: Session = Depends(get_db)):
    """Get all available locations with data"""
    locations = db.query(models.AQI.location).distinct().all()
    return {"locations": [loc[0] for loc in locations]}

@app.post("/init-data")
def initialize_mock_data(db: Session = Depends(get_db)):
    """Initialize database with mock data for demo purposes"""
    try:
        # Clear existing data
        db.query(models.AQI).delete()
        db.query(models.Forecast).delete()
        db.query(models.PollutionSource).delete()
        db.commit()
        
        # Generate new mock data
        mock_engine.generate_mock_aqi(db, hours_back=48)
        mock_engine.generate_mock_forecast(db)
        mock_engine.generate_mock_sources(db)
        
        return {"message": "Mock data initialized successfully", "status": "success"}
    except Exception as e:
        logger.error(f"Error initializing mock data: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to initialize mock data")

@app.get("/health-detailed")
def detailed_health_check(db: Session = Depends(get_db)):
    """Detailed health check including database connectivity"""
    try:
        # Test database connection
        aqi_count = db.query(models.AQI).count()
        forecast_count = db.query(models.Forecast).count()
        sources_count = db.query(models.PollutionSource).count()
        
        return {
            "status": "healthy",
            "service": "Vayu Mitra API",
            "database": "connected",
            "data_counts": {
                "aqi_records": aqi_count,
                "forecast_records": forecast_count,
                "source_records": sources_count
            }
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return {
            "status": "unhealthy",
            "service": "Vayu Mitra API",
            "database": "disconnected",
            "error": str(e)
        }

@app.post("/policy/simulate", response_model=schemas.PolicySimulationResponse)
def simulate_policy_impact(request: schemas.PolicySimulationRequest, db: Session = Depends(get_db)):
    """Simulate the impact of policy interventions on AQI"""
    try:
        # Get current AQI and sources
        current_aqi = db.query(models.AQI).filter(
            models.AQI.location == request.location
        ).order_by(desc(models.AQI.timestamp)).first()
        
        current_sources = db.query(models.PollutionSource).filter(
            models.PollutionSource.location == request.location
        ).order_by(desc(models.PollutionSource.timestamp)).first()
        
        if not current_aqi or not current_sources:
            raise HTTPException(status_code=404, detail="Data not found for location")
        
        # Calculate projected AQI based on reductions
        total_reduction = 0
        source_breakdown = current_sources.source_breakdown
        
        # Apply reductions to each source
        vehicle_impact = (source_breakdown.get("vehicles", 0) * request.vehicle_reduction) / 100
        industry_impact = (source_breakdown.get("industry", 0) * request.industry_reduction) / 100
        dust_impact = (source_breakdown.get("dust", 0) * request.dust_reduction) / 100
        biomass_impact = (source_breakdown.get("biomass_burning", 0) * request.biomass_reduction) / 100
        
        total_reduction = vehicle_impact + industry_impact + dust_impact + biomass_impact
        
        # Calculate projected AQI (simplified model)
        current_aqi_value = current_aqi.aqi
        projected_aqi = max(50, current_aqi_value * (1 - total_reduction / 100))
        improvement = ((current_aqi_value - projected_aqi) / current_aqi_value) * 100
        
        # Generate recommendations
        recommendations = []
        if request.vehicle_reduction > 0:
            recommendations.append(f"Implement vehicle restrictions to reduce {request.vehicle_reduction}% of vehicle emissions")
        if request.industry_reduction > 0:
            recommendations.append(f"Enforce industrial emission controls for {request.industry_reduction}% reduction")
        if request.dust_reduction > 0:
            recommendations.append(f"Implement dust control measures for {request.dust_reduction}% reduction")
        if request.biomass_reduction > 0:
            recommendations.append(f"Control biomass burning for {request.biomass_reduction}% reduction")
        
        if not recommendations:
            recommendations.append("No specific recommendations - consider implementing multiple interventions")
        
        return {
            "location": request.location,
            "current_aqi": current_aqi_value,
            "projected_aqi": int(projected_aqi),
            "improvement_percentage": round(improvement, 2),
            "recommendations": recommendations
        }
        
    except Exception as e:
        logger.error(f"Policy simulation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Policy simulation failed")