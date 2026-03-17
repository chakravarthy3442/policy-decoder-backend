from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

N8N_WEBHOOK = "https://vigneshrukh.app.n8n.cloud/webhook/analyze"

@app.get("/")
def home():
    return {"message": "AI Policy Decoder Backend Running"}

import time

@app.post("/analyze")
def analyze_policy(data: dict):

    for attempt in range(3):  # retry 3 times
        try:
            response = requests.post(N8N_WEBHOOK, json=data, timeout=30)

            if response.status_code == 200:
                return response.json()

        except Exception as e:
            print("Attempt failed:", e)

        time.sleep(2)  # wait 2 seconds before retry

    return {
        "error": "Failed to reach n8n webhook after 3 attempts"
    }