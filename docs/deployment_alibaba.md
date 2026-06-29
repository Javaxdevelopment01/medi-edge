# Alibaba Cloud ECS Deployment Guide

To satisfy the Hackathon requirements, the backend must run on Alibaba Cloud ECS. Here are the steps to deploy the MediEdge stack using Docker Compose.

## 1. Provision ECS Instance
- Log in to the Alibaba Cloud Console.
- Go to **Elastic Compute Service (ECS)** and create a new instance.
- Choose **Ubuntu 22.04 LTS** (or similar Linux distro).
- Ensure the Security Group allows inbound traffic on:
    - Port `80` or `3000` (Frontend)
    - Port `8000` (Backend API)
    - Port `1883` (MQTT)
    - Port `22` (SSH)

## 2. Install Docker & Docker Compose
SSH into your ECS instance and run:

```bash
sudo apt update
sudo apt install -y docker.io docker-compose-v2 git
sudo systemctl enable --now docker
```

## 3. Clone Repository & Configure Environment
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/medi-edge.git
cd medi-edge
cp .env.example .env
```
Edit the `.env` file with `nano .env` and insert your API keys (Qwen Cloud, SendGrid) and database credentials.

## 4. Run the Stack
Start all services in detached mode:
```bash
sudo docker compose up -d
```

## 5. Verify Services
Check if the containers are running correctly:
```bash
sudo docker compose ps
sudo docker compose logs -f backend
```

Your API will be available at `http://<ECS_PUBLIC_IP>:8000` and the dashboard at `http://<ECS_PUBLIC_IP>:3000`. The MQTT broker will be listening on `mqtt://<ECS_PUBLIC_IP>:1883`. Update the ESP32 firmware with this IP.
