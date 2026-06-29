from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.sql import func
from database import Base
from pydantic import BaseModel
from datetime import datetime

# SQLAlchemy Model
class VitalSign(Base):
    __tablename__ = "vital_signs"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, index=True)
    heart_rate = Column(Float)
    spo2 = Column(Float)
    temperature = Column(Float)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

# Pydantic Models for validation
class VitalSignCreate(BaseModel):
    device_id: str
    heart_rate: float
    spo2: float
    temperature: float

class VitalSignResponse(VitalSignCreate):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True

class ChatRequest(BaseModel):
    message: str
