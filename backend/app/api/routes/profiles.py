from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.user import ProfileUpdate

router = APIRouter(prefix="/profiles", tags=["profiles"])


@router.get("/me")
def get_profile(user: User = Depends(get_current_user)):
    return {
        "email": user.email,
        "height_cm": user.height_cm,
        "weight_kg": user.weight_kg,
        "age": user.age,
        "training_days": user.training_days.split(",") if user.training_days else [],
        "long_training_days": user.long_training_days.split(",") if user.long_training_days else [],
        "latest_race_modality": user.latest_race_modality,
        "latest_race_performance": user.latest_race_performance,
    }


@router.put("/me")
def update_profile(payload: ProfileUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    user.height_cm = payload.height_cm
    user.weight_kg = payload.weight_kg
    user.age = payload.age
    user.training_days = ",".join(payload.training_days)
    user.long_training_days = ",".join(payload.long_training_days)
    user.latest_race_modality = payload.latest_race_modality
    user.latest_race_performance = payload.latest_race_performance
    db.commit()
    db.refresh(user)
    return {"updated": True}