# MediEdge — AI Health Monitoring Agent

MediEdge is an IoT health monitoring agent developed for the **Global AI Hackathon Series with QwenCloud**. 
It collects vital signs in real-time, leverages Qwen Cloud AI for anomaly detection and trend analysis, and automatically alerts medical professionals and patients when critical thresholds are crossed.

## Architecture

*   **Edge Layer:** ESP32 microcontroller with MAX30100 (SpO2 + BPM) and DS18B20 (Temperature) sensors.
*   **Communication:** MQTT protocol with a Mosquitto broker.
*   **Cloud & AI:** Alibaba Cloud ECS deployment, Qwen-Plus model for analysis.
*   **Application:** FastAPI (Python) backend, React.js frontend.

## Installation & Usage

Please see the [Alibaba Cloud Deployment Guide](docs/deployment_alibaba.md) for detailed instructions on how to deploy this project.

1.  Clone the repository.
2.  Copy `.env.example` to `.env` and fill in your credentials.
3.  Run `docker compose up -d` to start all services.
4.  Access the dashboard at `http://localhost:3000`.
