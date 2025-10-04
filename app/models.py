from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from database import Base

class AQI(Base):
    __tablename__ = "aqi_data"
    
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, index=True)
    latitude = Column(Float)
    longitude = Column(Float) 
    aqi = Column(Integer)
    pollutant = Column(String)
    timestamp = Column(DateTime)

class Forecast(Base):
    __tablename__ = "forecasts"
    
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, index=True)
    forecast_data = Column(JSON)  # Stores forecast JSON
    timestamp = Column(DateTime)

class PollutionSource(Base):
    __tablename__ = "pollution_sources"
    
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, index=True)
    source_breakdown = Column(JSON)  # {"vehicles": 35, "industry": 25, ...}
    timestamp = Column(DateTime)