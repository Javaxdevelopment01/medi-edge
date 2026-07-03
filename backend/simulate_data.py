import paho.mqtt.client as mqtt
import time
import json
import random

broker_address = "test.mosquitto.org"
port = 1883
topic = "mediedge/vitals"

client = mqtt.Client()
client.connect(broker_address, port)

print("Starting to simulate patient data...")
try:
    while True:
        # Simulate realistic vitals
        data = {
            "patient_id": "patient_001",
            "heart_rate": random.randint(60, 100),
            "spo2": random.randint(95, 100),
            "temperature": round(random.uniform(36.0, 37.5), 1)
        }
        
        payload = json.dumps(data)
        client.publish(topic, payload)
        print(f"Published: {payload}")
        
        time.sleep(3) # Send every 3 seconds
except KeyboardInterrupt:
    print("Simulation stopped.")
    client.disconnect()
