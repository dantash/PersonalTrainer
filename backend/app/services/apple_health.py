from fastapi import HTTPException
import requests

class AppleHealthService:
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.base_url = "https://api.applehealth.com/v1"

    def fetch_workout_data(self):
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        response = requests.get(f"{self.base_url}/workouts", headers=headers)

        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail="Failed to fetch workout data from Apple Health")

        return response.json()