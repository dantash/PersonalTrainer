from fastapi import APIRouter, HTTPException
from typing import List
from ..schemas.workout import WorkoutCreate, WorkoutUpdate, Workout
from ..models.workout import Workout as WorkoutModel
from ..db.session import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/workouts/", response_model=Workout)
def create_workout(workout: WorkoutCreate, db: Session = next(get_db())):
    db_workout = WorkoutModel(**workout.dict())
    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db_workout

@router.get("/workouts/", response_model=List[Workout])
def get_workouts(skip: int = 0, limit: int = 10, db: Session = next(get_db())):
    workouts = db.query(WorkoutModel).offset(skip).limit(limit).all()
    return workouts

@router.get("/workouts/{workout_id}", response_model=Workout)
def get_workout(workout_id: int, db: Session = next(get_db())):
    workout = db.query(WorkoutModel).filter(WorkoutModel.id == workout_id).first()
    if workout is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    return workout

@router.put("/workouts/{workout_id}", response_model=Workout)
def update_workout(workout_id: int, workout: WorkoutUpdate, db: Session = next(get_db())):
    db_workout = db.query(WorkoutModel).filter(WorkoutModel.id == workout_id).first()
    if db_workout is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    for key, value in workout.dict(exclude_unset=True).items():
        setattr(db_workout, key, value)
    db.commit()
    db.refresh(db_workout)
    return db_workout