import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from models import AQI, Forecast, PollutionSource

# Delhi-NCR locations
LOCATIONS = [
    "Delhi-Central", "Delhi-North", "Delhi-South", "Delhi-East", "Delhi-West",
    "Noida", "Gurugram", "Ghaziabad", "Faridabad"
]

POLLUTANTS = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]

def generate_mock_aqi(db: Session, hours_back=24):
    """Generate mock AQI data for the last 24 hours"""
    base_time = datetime.now() - timedelta(hours=hours_back)
    
    for hour in range(hours_back):
        timestamp = base_time + timedelta(hours=hour)
        for location in LOCATIONS:
            # Simulate diurnal pattern: higher AQI at night and morning
            hour_of_day = timestamp.hour
            if 6 <= hour_of_day <= 10 or 18 <= hour_of_day <= 22:
                base_aqi = random.randint(150, 300)  # Poor to very poor
            else:
                base_aqi = random.randint(80, 180)   # Moderate to poor
                
            aqi_entry = AQI(
                location=location,
                latitude=28.6139 + random.uniform(-0.5, 0.5),
                longitude=77.2090 + random.uniform(-0.5, 0.5),
                aqi=base_aqi,
                pollutant=random.choice(POLLUTANTS),
                timestamp=timestamp
            )
            db.add(aqi_entry)
    
    db.commit()
    print(f"Generated mock AQI data for {hours_back} hours")

def generate_mock_forecast(db: Session):
    """Generate mock forecast data for the next 72 hours"""
    base_time = datetime.now()
    
    for location in LOCATIONS:
        forecast_data = {}
        for hour in range(72):
            timestamp = base_time + timedelta(hours=hour)
            # Simulate some pattern in forecast
            aqi = random.randint(50, 250)
            forecast_data[timestamp.isoformat()] = aqi
            
        forecast_entry = Forecast(
            location=location,
            forecast_data=forecast_data,
            timestamp=base_time
        )
        db.add(forecast_entry)
    
    db.commit()
    print("Generated mock forecast data for 72 hours")

def generate_mock_sources(db: Session):
    """Generate mock pollution source breakdown"""
    base_time = datetime.now()
    
    for location in LOCATIONS:
        # Random source breakdown that sums to 100
        vehicles = random.randint(20, 40)
        industry = random.randint(10, 30)
        dust = random.randint(15, 35)
        biomass = 100 - vehicles - industry - dust
        
        source_breakdown = {
            "vehicles": vehicles,
            "industry": industry,
            "dust": dust,
            "biomass_burning": biomass
        }
        
        source_entry = PollutionSource(
            location=location,
            source_breakdown=source_breakdown,
            timestamp=base_time
        )
        db.add(source_entry)
    
    db.commit()
    print("Generated mock pollution source data")

if __name__ == "__main__":
    from .database import SessionLocal
    db = SessionLocal()
    generate_mock_aqi(db)
    generate_mock_forecast(db)
    generate_mock_sources(db)
    db.close()