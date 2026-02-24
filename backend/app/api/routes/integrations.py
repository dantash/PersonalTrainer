from fastapi import APIRouter, Depends
from app.services.garmin import fetch_garmin_data
from app.services.apple_health import fetch_apple_health_data
from app.schemas.workout import WorkoutData

router = APIRouter()

@router.get("/garmin")
async def get_garmin_workout_data(user_id: int):
    data = await fetch_garmin_data(user_id)
    return {"garmin_data": data}

@router.get("/apple_health")
async def get_apple_health_workout_data(user_id: int):
    data = await fetch_apple_health_data(user_id)
    return {"apple_health_data": data}