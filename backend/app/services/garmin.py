from fastapi import HTTPException
import requests

GARMIN_API_URL = "https://api.garmin.com"  # Replace with actual Garmin API URL
GARMIN_ACCESS_TOKEN = "your_access_token"  # Replace with actual access token

def fetch_workout_data(user_id: str):
    headers = {
        "Authorization": f"Bearer {GARMIN_ACCESS_TOKEN}"
    }
    response = requests.get(f"{GARMIN_API_URL}/workouts/{user_id}", headers=headers)

    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Error fetching workout data from Garmin")

    return response.json()

def fetch_performance_data(user_id: str):
    headers = {
        "Authorization": f"Bearer {GARMIN_ACCESS_TOKEN}"
    }
    response = requests.get(f"{GARMIN_API_URL}/performance/{user_id}", headers=headers)

    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Error fetching performance data from Garmin")

    return response.json()