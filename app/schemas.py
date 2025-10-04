from pydantic import BaseModel
from datetime import datetime
from typing import Dict, List, Optional

class AQI(BaseModel):
    id: int
    location: str
    latitude: float
    longitude: float
    aqi: int
    pollutant: str
    timestamp: datetime

    class Config:
        from_attributes = True

class Forecast(BaseModel):
    id: int
    location: str
    forecast_data: Dict[str, int]  # {timestamp: aqi}
    timestamp: datetime

    class Config:
        from_attributes = True

class PollutionSource(BaseModel):
    id: int
    location: str
    source_breakdown: Dict[str, int]  # {"vehicles": 35, "industry": 25, ...}
    timestamp: datetime

    class Config:
        from_attributes = True

# Response models for API
class AQIResponse(BaseModel):
    current_aqi: AQI
    health_advice: str

class ForecastResponse(BaseModel):
    location: str
    forecasts: Dict[str, int]  # Changed from List to Dict for consistency

class SourceResponse(BaseModel):
    location: str
    sources: Dict[str, int]
    dominant_source: str

class HealthAlert(BaseModel):
    level: str  # "good", "moderate", "poor", etc.
    message: str
    precautions: List[str]

class LocationInfo(BaseModel):
    name: str
    latitude: float
    longitude: float
    last_updated: datetime

class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Dict] = None

class PolicySimulationRequest(BaseModel):
    location: str
    vehicle_reduction: int = 0
    industry_reduction: int = 0
    dust_reduction: int = 0
    biomass_reduction: int = 0

class PolicySimulationResponse(BaseModel):
    location: str
    current_aqi: int
    projected_aqi: int
    improvement_percentage: float
    recommendations: List[str]