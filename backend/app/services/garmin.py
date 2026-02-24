import hashlib
import hmac
from datetime import datetime, timedelta, timezone

import httpx
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.workout import IntegrationAccount, IntegrationType


def build_connect_url(state: str) -> str:
    return (
        f"{settings.garmin_authorize_url}"
        f"?response_type=code&client_id={settings.garmin_client_id}"
        f"&redirect_uri={settings.garmin_redirect_uri}&state={state}"
    )


async def exchange_code_for_tokens(code: str) -> dict:
    async with httpx.AsyncClient(timeout=20) as client:
        rsp = await client.post(
            settings.garmin_token_url,
            data={
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": settings.garmin_redirect_uri,
                "client_id": settings.garmin_client_id,
                "client_secret": settings.garmin_client_secret,
            },
        )
    rsp.raise_for_status()
    return rsp.json()


def verify_webhook_signature(raw: bytes, signature: str | None) -> bool:
    if not signature:
        return False
    expected = hmac.new(settings.garmin_webhook_secret.encode("utf-8"), raw, hashlib.sha256).hexdigest()
    received = signature.replace("sha256=", "").strip()
    return hmac.compare_digest(expected, received)


async def _refresh_token(acc: IntegrationAccount) -> tuple[bool, str | None]:
    if not acc.refresh_token:
        return False, "missing_refresh_token"

    async with httpx.AsyncClient(timeout=20) as client:
        rsp = await client.post(
            settings.garmin_token_url,
            data={
                "grant_type": "refresh_token",
                "refresh_token": acc.refresh_token,
                "client_id": settings.garmin_client_id,
                "client_secret": settings.garmin_client_secret,
            },
        )

    if rsp.status_code >= 400:
        return False, f"http_{rsp.status_code}:{rsp.text[:200]}"

    data = rsp.json()
    acc.access_token = data.get("access_token", acc.access_token)
    acc.refresh_token = data.get("refresh_token", acc.refresh_token)
    expires_in = data.get("expires_in")
    if expires_in is not None:
        acc.token_expires_at = datetime.now(timezone.utc) + timedelta(seconds=int(expires_in))
    acc.last_refresh_at = datetime.now(timezone.utc)
    acc.last_refresh_error = None
    acc.refresh_fail_count = 0
    return True, None


async def refresh_due_tokens(db: Session, *, force: bool = False) -> dict:
    now = datetime.now(timezone.utc)
    refresh_before = now + timedelta(minutes=settings.garmin_refresh_before_expiry_minutes)

    rows = db.query(IntegrationAccount).filter(
        IntegrationAccount.integration_type == IntegrationType.GARMIN,
        IntegrationAccount.refresh_token.is_not(None),
    ).all()

    stats = {"total": len(rows), "refreshed": 0, "failed": 0, "skipped": 0}

    for row in rows:
        due = force or (row.token_expires_at is None) or (row.token_expires_at <= refresh_before) or (not row.access_token)
        if not due:
            stats["skipped"] += 1
            continue

        ok, error = await _refresh_token(row)
        if ok:
            stats["refreshed"] += 1
        else:
            row.last_refresh_at = datetime.now(timezone.utc)
            row.last_refresh_error = error
            row.refresh_fail_count = (row.refresh_fail_count or 0) + 1
            stats["failed"] += 1

    db.commit()
    return stats