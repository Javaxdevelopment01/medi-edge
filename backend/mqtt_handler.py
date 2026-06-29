import os
import json
import paho.mqtt.client as mqtt
from database import SessionLocal
from models import VitalSign
from qwen_agent import analyze_vitals
from notifier import send_alert_email

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "mediedge/vitals")

def on_connect(client, userdata, flags, rc):
    print(f"Connected to MQTT broker with result code {rc}")
    client.subscribe(MQTT_TOPIC)

def on_message(client, userdata, msg):
    print(f"Received message on {msg.topic}: {msg.payload.decode()}")
    try:
        data = json.loads(msg.payload.decode())
        
        # Save to DB
        db = SessionLocal()
        new_vital = VitalSign(
            device_id=data.get("device_id", "Unknown"),
            heart_rate=data.get("heart_rate", 0),
            spo2=data.get("spo2", 0),
            temperature=data.get("temperature", 0)
        )
        db.add(new_vital)
        db.commit()
        db.refresh(new_vital)
        db.close()

        # Basic Threshold Check before AI Analysis
        hr = data.get("heart_rate", 0)
        spo2 = data.get("spo2", 0)
        temp = data.get("temperature", 0)

        if hr > 100 or hr < 50 or spo2 < 95 or temp > 37.5:
            # Trigger AI Analysis
            analysis = analyze_vitals(data)
            print("Anomaly Detected! AI Analysis:", analysis)
            
            # Send Email Alert
            send_alert_email(
                subject=f"URGENT: Vital Signs Anomaly - Device {new_vital.device_id}",
                content=f"Vitals: {data}<br><br>AI Analysis:<br>{analysis}"
            )
            
    except Exception as e:
        print(f"Error processing MQTT message: {e}")

def start_mqtt_client():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    
    try:
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        client.loop_start()
    except Exception as e:
        print(f"Failed to connect to MQTT Broker: {e}")
