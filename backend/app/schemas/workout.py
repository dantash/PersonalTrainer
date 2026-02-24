from datetime import date, datetime
from pydantic import BaseModel, Field


class PlanCreateIn(BaseModel):
    title: str
    modality: str
    weeks: int = Field(ge=2, le=40)
    include_current_workouts: bool = False
    best_recent_performance: str
    performance_distance_km: float


class WorkoutCreateIn(BaseModel):
    plan_id: int
    date: date
    title: str
    details: str
    planned_distance_km: float = 0


class WorkoutCompleteIn(BaseModel):
    avg_speed: float | None = None
    intervals: str | None = None


class AppleSyncItem(BaseModel):
    external_activity_id: str
    workout_date: datetime
    sport: str
    distance_km: float | None = None
    avg_speed: float | None = None
    intervals: str | None = None


class AppleSyncIn(BaseModel):
    items: list[AppleSyncItem]