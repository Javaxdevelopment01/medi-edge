import os
import requests
from dotenv import load_dotenv

load_dotenv()

QWEN_API_KEY = os.getenv("QWEN_API_KEY")
QWEN_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions" # Based on standard Qwen compatible API

def analyze_vitals(vitals_data):
    if not QWEN_API_KEY:
        print("Warning: QWEN_API_KEY not set")
        return "Qwen API Key not configured."

    headers = {
        "Authorization": f"Bearer {QWEN_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
    You are an AI Health Monitoring Agent. Analyze the following vital signs and determine if there's any anomaly.
    Vitals: {vitals_data}
    
    If the Heart Rate is > 100 or < 50, SpO2 < 95%, or Temperature > 37.5C, it should be considered an anomaly.
    Provide a brief, professional medical analysis.
    """

    payload = {
        "model": "qwen-plus",
        "messages": [
            {"role": "system", "content": "You are a medical AI assistant."},
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(QWEN_URL, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Error calling Qwen API: {e}")
        return "Failed to analyze data via Qwen Cloud."

def chat_with_agent(message: str, recent_vitals: str):
    if not QWEN_API_KEY:
        return "Qwen API Key not configured."

    headers = {
        "Authorization": f"Bearer {QWEN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "qwen-plus",
        "messages": [
            {"role": "system", "content": f"You are MediEdge, an AI Health Assistant. The patient's recent vitals are: {recent_vitals}. Answer their questions kindly and professionally based on this data."},
            {"role": "user", "content": message}
        ]
    }

    try:
        response = requests.post(QWEN_URL, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Error calling Qwen API: {e}")
        return "Failed to communicate with Qwen Cloud."
