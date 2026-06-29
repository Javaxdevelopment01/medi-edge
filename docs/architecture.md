# Architecture Diagram

This document illustrates the complete architecture of the **MediEdge** project.

## High Level Overview

```mermaid
graph TD
    %% Edge Devices
    subgraph "Edge (ESP32)"
        Sensors[MAX30100 & DS18B20] --> ESP32
        ESP32 --> SDCard[(SD Card\nOffline Storage)]
        ESP32 --> LCD[LCD 16x2]
        ESP32 --> Buzzer[Buzzer]
    end

    %% Communication
    ESP32 -- "MQTT / JSON" --> Mosquitto[Mosquitto Broker]

    %% Backend Services
    subgraph "Backend Services (Alibaba ECS)"
        Mosquitto --> FastAPI[FastAPI Backend]
        FastAPI --> Postgres[(PostgreSQL)]
        FastAPI -- "API REST" --> Qwen[Qwen Cloud AI]
        FastAPI -- "SMTP" --> SendGrid[SendGrid Email]
    end

    %% Frontend
    subgraph "Client App"
        FastAPI -- "REST / WebSocket" --> React[React.js Frontend]
        React --> User[Patient/Doctor]
    end
```

## Data Flow
1.  **Sensing:** The ESP32 constantly reads SpO2, BPM, and Temperature.
2.  **Edge Processing:** If values exceed safe ranges, it instantly alerts locally via the buzzer and LCD.
3.  **Transmission:** Data is serialized to JSON and published to an MQTT topic every 30 seconds.
4.  **Ingestion:** Mosquitto receives the message, and the FastAPI backend, running as an MQTT client, consumes it.
5.  **Storage & AI Analysis:** Data is stored in PostgreSQL. The backend queries the **Qwen Cloud API** to perform anomaly detection and trend analysis.
6.  **Alerting:** If Qwen detects a critical trend, the backend triggers an email alert via SendGrid to the registered doctor.
7.  **Visualization:** The React dashboard fetches historical data and real-time streams to display charts. It also offers a chat interface to interact with the Qwen Agent for health insights.
