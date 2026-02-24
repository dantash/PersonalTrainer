from pydantic import BaseModel
from typing import List, Optional

class Exercise(BaseModel):
    name: str
    sets: int
    reps: int
    weight: Optional[float] = None  # Weight can be optional for bodyweight exercises

class WorkoutPlan(BaseModel):
    title: str
    description: Optional[str] = None
    exercises: List[Exercise]
    duration: int  # Duration in minutes
    workout_type: str  # e.g., strength, cardio, flexibility

class WorkoutPerformance(BaseModel):
    workout_id: str
    date: str  # Date of the workout
    duration: int  # Duration in minutes
    calories_burned: Optional[int] = None
    notes: Optional[str] = None  # Any additional notes about the workout