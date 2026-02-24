import json
import secrets
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, Header, Query, Request
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db.session import get_db
from app.core.security import get_current_user
from app.core.config import settings
from app.models.user import User
from app.models.workout import IntegrationAccount, IntegrationType, ExternalActivity
from app.schemas.workout import AppleSyncIn
from app.services.garmin import build_connect_url, exchange_code_for_tokens, verify_webhook_signature, refresh_due_tokens
from app.services.apple_health import ingest_activity

router = APIRouter(prefix="/integrations", tags=["integrations"])


def _require_admin(x_admin_key: str | None = Header(default=None)):
    if x_admin_key != settings.admin_api_key:
        raise HTTPException(status_code=401, detail="Invalid admin key")


@router.get("/garmin/connect")
def garmin_connect(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    state = secrets.token_urlsafe(24)
    acc = db.query(IntegrationAccount).filter(
        IntegrationAccount.user_id == user.id,
        IntegrationAccount.integration_type == IntegrationType.GARMIN,
    ).first()
    if not acc:
        acc = IntegrationAccount(user_id=user.id, integration_type=IntegrationType.GARMIN)
        db.add(acc)

    acc.oauth_state = state
    db.commit()
    return {"authorize_url": build_connect_url(state)}


@router.get("/garmin/callback")
async def garmin_callback(code: str = Query(...), state: str = Query(...), db: Session = Depends(get_db)):
    acc = db.query(IntegrationAccount).filter(
        IntegrationAccount.integration_type == IntegrationType.GARMIN,
        IntegrationAccount.oauth_state == state,
    ).first()
    if not acc:
        raise HTTPException(status_code=400, detail="Invalid state")

    token_data = await exchange_code_for_tokens(code)
    acc.access_token = token_data.get("access_token")
    acc.refresh_token = token_data.get("refresh_token")
    if token_data.get("user_id"):
        acc.external_user_id = str(token_data["user_id"])
    if token_data.get("expires_in") is not None:
        acc.token_expires_at = datetime.now(timezone.utc) + timedelta(seconds=int(token_data["expires_in"]))
    acc.oauth_state = None
    db.commit()
    return {"connected": True}


@router.post("/garmin/map-user")
def map_garmin_user(payload: dict, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    external_user_id = str(payload.get("external_user_id", "")).strip()
    if not external_user_id:
        raise HTTPException(status_code=400, detail="external_user_id is required")

    acc = db.query(IntegrationAccount).filter(
        IntegrationAccount.user_id == user.id,
        IntegrationAccount.integration_type == IntegrationType.GARMIN,
    ).first()
    if not acc:
        acc = IntegrationAccount(user_id=user.id, integration_type=IntegrationType.GARMIN)
        db.add(acc)

    acc.external_user_id = external_user_id
    db.commit()
    return {"mapped": True}


@router.post("/garmin/webhook")
async def garmin_webhook(
    request: Request,
    x_garmin_signature: str | None = Header(default=None),
    x_hub_signature_256: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    raw = await request.body()
    signature = x_garmin_signature or x_hub_signature_256
    if not verify_webhook_signature(raw, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")

    payload = json.loads(raw.decode("utf-8"))
    ext_user = str(payload.get("userId", "")).strip()
    if not ext_user:
        raise HTTPException(status_code=400, detail="Missing userId")

    acc = db.query(IntegrationAccount).filter(
        IntegrationAccount.integration_type == IntegrationType.GARMIN,
        IntegrationAccount.external_user_id == ext_user,
    ).first()
    if not acc:
        raise HTTPException(status_code=404, detail="Integration user not mapped")

    ingested = 0
    for a in payload.get("activities", []):
        if not a.get("isCompleted", True) or not a.get("startTime"):
            continue

        ok = await ingest_activity(
            db,
            user_id=acc.user_id,
            source="garmin",
            external_activity_id=str(a.get("activityId")),
            activity_date=datetime.fromisoformat(a["startTime"]).date(),
            sport=a.get("sport", "running"),
            distance_km=(a.get("distanceMeters") or 0) / 1000 if a.get("distanceMeters") is not None else None,
            avg_speed=a.get("averageSpeed"),
            intervals=a.get("intervals"),
            payload=a,
        )
        if ok:
            ingested += 1

    return {"ingested": ingested}


@router.post("/apple-health/sync")
async def apple_sync(payload: AppleSyncIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    synced = 0
    for item in payload.items:
        ok = await ingest_activity(
            db,
            user_id=user.id,
            source="apple_health",
            external_activity_id=item.external_activity_id,
            activity_date=item.workout_date.date(),
            sport=item.sport,
            distance_km=item.distance_km,
            avg_speed=item.avg_speed,
            intervals=item.intervals,
            payload=item.model_dump(mode="json"),
        )
        if ok:
            synced += 1
    return {"synced": synced}


@router.post("/admin/garmin/refresh")
async def admin_refresh(
    force: bool = Query(default=True),
    db: Session = Depends(get_db),
    _: None = Depends(_require_admin),
):
    return await refresh_due_tokens(db, force=force)


@router.get("/diagnostics")
def diagnostics(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    garmin_acc = db.query(IntegrationAccount).filter(
        IntegrationAccount.user_id == user.id,
        IntegrationAccount.integration_type == IntegrationType.GARMIN,
    ).first()

    return {
        "garmin": {
            "connected": bool(garmin_acc and garmin_acc.access_token),
            "external_user_id": garmin_acc.external_user_id if garmin_acc else None,
            "last_refresh_at": garmin_acc.last_refresh_at if garmin_acc else None,
            "last_refresh_error": garmin_acc.last_refresh_error if garmin_acc else None,
            "refresh_fail_count": garmin_acc.refresh_fail_count if garmin_acc else 0,
            "last_sync_at": db.query(func.max(ExternalActivity.created_at)).filter(
                ExternalActivity.user_id == user.id, ExternalActivity.source == "garmin"
            ).scalar(),
        },
        "apple_health": {
            "last_sync_at": db.query(func.max(ExternalActivity.created_at)).filter(
                ExternalActivity.user_id == user.id, ExternalActivity.source == "apple_health"
            ).scalar(),
        },
    }