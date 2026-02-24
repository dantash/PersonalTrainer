from datetime import date, datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.workout import Workout, Plan, Modality, PlanStatus
from app.schemas.workout import WorkoutCreateIn, WorkoutCompleteIn, PlanCreateIn
from app.services.ai_planner import generate_plan

router = APIRouter(prefix="/workouts", tags=["workouts"])


@router.post("/plans")
def create_plan(payload: PlanCreateIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    try:
        modality = Modality(payload.modality.lower())
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid modality")

    plan = Plan(
        user_id=user.id,
        title=payload.title,
        modality=modality,
        weeks=payload.weeks,
        include_current_workouts=payload.include_current_workouts,
        best_recent_performance=payload.best_recent_performance,
        performance_distance_km=payload.performance_distance_km,
        status=PlanStatus.ACTIVE,
    )
    db.add(plan)
    db.flush()

    profile = {
        "height_cm": user.height_cm,
        "weight_kg": user.weight_kg,
        "age": user.age,
        "training_days": user.training_days.split(",") if user.training_days else [],
        "long_training_days": user.long_training_days.split(",") if user.long_training_days else [],
        "latest_race_modality": user.latest_race_modality,
        "latest_race_performance": user.latest_race_performance,
    }
    plan_data = payload.model_dump()
    workouts = generate_plan(profile, plan_data)
    for item in workouts:
        db.add(
            Workout(
                plan_id=plan.id,
                date=date.fromisoformat(item["date"]),
                title=item["title"],
                details=item["details"],
                planned_distance_km=float(item.get("planned_distance_km", 0)),
            )
        )

    db.commit()
    db.refresh(plan)
    return {"id": plan.id}


@router.get("/plans")
def list_plans(status: str | None = None, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    q = db.query(Plan).filter(Plan.user_id == user.id)
    if status:
        try:
            q = q.filter(Plan.status == PlanStatus(status.lower()))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid status")
    rows = q.order_by(Plan.created_at.desc()).all()
    return [
        {
            "id": r.id,
            "title": r.title,
            "status": r.status.value,
            "modality": r.modality.value,
            "weeks": r.weeks,
        }
        for r in rows
    ]


@router.get("/plans/{plan_id}")
def get_plan(plan_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    plan = db.query(Plan).filter(Plan.id == plan_id, Plan.user_id == user.id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    plan_workouts = db.query(Workout).filter(Workout.plan_id == plan_id).order_by(Workout.date.asc(), Workout.id.asc()).all()
    return {
        "id": plan.id,
        "title": plan.title,
        "status": plan.status.value,
        "modality": plan.modality.value,
        "workouts": [
            {
                "id": w.id,
                "date": w.date,
                "title": w.title,
                "details": w.details,
                "planned_distance_km": w.planned_distance_km,
                "completed": w.completed,
            }
            for w in plan_workouts
        ],
    }


@router.post("")
def create_workout(payload: WorkoutCreateIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    plan = db.query(Plan).filter(Plan.id == payload.plan_id, Plan.user_id == user.id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    row = Workout(
        plan_id=payload.plan_id,
        date=payload.date,
        title=payload.title,
        details=payload.details,
        planned_distance_km=payload.planned_distance_km,
        completed=False,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@router.patch("/{workout_id}/complete")
def complete_workout(
    workout_id: int,
    payload: WorkoutCompleteIn,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    row = (
        db.query(Workout)
        .join(Plan, Plan.id == Workout.plan_id)
        .filter(Workout.id == workout_id, Plan.user_id == user.id)
        .first()
    )
    if not row:
        raise HTTPException(status_code=404, detail="Workout not found")

    row.completed = True
    row.completed_at = datetime.now(timezone.utc)
    row.avg_speed = payload.avg_speed
    row.intervals = payload.intervals
    db.commit()
    db.refresh(row)
    return row


@router.get("/today")
def get_today(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return (
        db.query(Workout)
        .join(Plan, Plan.id == Workout.plan_id)
        .filter(Plan.user_id == user.id, Workout.date == date.today())
        .order_by(Workout.date.asc(), Workout.id.asc())
        .all()
    )