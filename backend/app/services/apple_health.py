import json
from datetime import datetime, timezone, date

from sqlalchemy.orm import Session

from app.models.workout import ExternalActivity, Workout, Plan, Modality


def _map_modality(sport: str) -> Modality:
    normalized = (sport or "").lower()
    if "tri" in normalized:
        return Modality.TRIATHLON
    if "dua" in normalized:
        return Modality.DUATHLON
    if "cycl" in normalized or "bike" in normalized:
        return Modality.CYCLING
    if "lift" in normalized or "strength" in normalized:
        return Modality.LIFTING
    return Modality.RUNNING


async def ingest_activity(
    db: Session,
    *,
    user_id: int,
    source: str,
    external_activity_id: str,
    activity_date: date,
    sport: str,
    distance_km: float | None,
    avg_speed: float | None,
    intervals: str | None,
    payload: dict,
) -> bool:
    exists = db.query(ExternalActivity).filter(
        ExternalActivity.source == source,
        ExternalActivity.external_activity_id == external_activity_id,
    ).first()
    if exists:
        return False

    modality = _map_modality(sport)

    db.add(
        ExternalActivity(
            user_id=user_id,
            source=source,
            external_activity_id=external_activity_id,
            activity_date=activity_date,
            modality=modality,
            distance_km=distance_km,
            avg_speed=avg_speed,
            intervals=intervals,
            payload_json=json.dumps(payload)[:4000],
        )
    )

    workouts = (
        db.query(Workout)
        .join(Plan, Plan.id == Workout.plan_id)
        .filter(
            Plan.user_id == user_id,
            Plan.modality == modality,
            Workout.date == activity_date,
            Workout.completed.is_(False),
        )
        .all()
    )

    for row in workouts:
        row.completed = True
        row.completed_at = datetime.now(timezone.utc)
        row.avg_speed = avg_speed
        row.intervals = intervals
        row.source = source
        row.external_activity_id = external_activity_id

    db.commit()
    return True