import json
import os
from API_SRC.api.api_client import APIClient
from API_SRC.config.config import USERNAME, PASSWORD


def create_token():
    payload = {
        "username": os.getenv("API_USERNAME", USERNAME),
        "password": os.getenv("API_PASSWORD", PASSWORD)
    }

    # Prepare payload as JSON string to calculate Content-Length
    payload_str = json.dumps(payload)
    content_length = str(len(payload_str.encode('utf-8')))  # Convert to bytes for correct length

    headers = {
        "Content-Type": "application/json",
        "Content-Length": content_length
    }

    return APIClient.post("/auth", json=payload, headers=headers)
