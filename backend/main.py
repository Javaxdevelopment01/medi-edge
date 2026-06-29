from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import models
from mqtt_handler import start_mqtt_client
from qwen_agent import chat_with_agent

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MediEdge API")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start MQTT Background Task on Startup
@app.on_event("startup")
def startup_event():
    start_mqtt_client()

@app.get("/vitals", response_model=list[models.VitalSignResponse])
def get_vitals(limit: int = 50, db: Session = Depends(get_db)):
    vitals = db.query(models.VitalSign).order_by(models.VitalSign.timestamp.desc()).limit(limit).all()
    return vitals

@app.post("/chat")
def chat(request: models.ChatRequest, db: Session = Depends(get_db)):
    recent_vital = db.query(models.VitalSign).order_by(models.VitalSign.timestamp.desc()).first()
    recent_vitals_str = "No recent data available."
    if recent_vital:
        recent_vitals_str = f"HR: {recent_vital.heart_rate} bpm, SpO2: {recent_vital.spo2}%, Temp: {recent_vital.temperature}C"
    
    response = chat_with_agent(request.message, recent_vitals_str)
    return {"reply": response}
