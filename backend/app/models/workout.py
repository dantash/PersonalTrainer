import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Date, ForeignKey, Enum, UniqueConstraint

from app.db.base import Base


class Modality(str, enum.Enum):
    RUNNING = "running"
    TRIATHLON = "triathlon"
    DUATHLON = "duathlon"
    CYCLING = "cycling"
    LIFTING = "lifting"


class PlanStatus(str, enum.Enum):
    ACTIVE = "active"
    STOPPED = "stopped"
    COMPLETED = "completed"


class IntegrationType(str, enum.Enum):
    GARMIN = "garmin"
    APPLE_HEALTH = "apple_health"


class Plan(Base):
    __tablename__ = "plans"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    title = Column(String(255), nullable=False)
    modality = Column(Enum(Modality), nullable=False)
    weeks = Column(Integer, nullable=False)
    include_current_workouts = Column(Boolean, default=False)
    best_recent_performance = Column(String(255), nullable=False)
    performance_distance_km = Column(Float, nullable=False)
    status = Column(Enum(PlanStatus), default=PlanStatus.ACTIVE)
    created_at = Column(DateTime, default=datetime.utcnow)


class Workout(Base):
    __tablename__ = "workouts"

    id = Column(Integer, primary_key=True)
    plan_id = Column(Integer, ForeignKey("plans.id"), index=True, nullable=False)
    date = Column(Date, nullable=False)
    title = Column(String(255), nullable=False)
    details = Column(String(1000), nullable=False)
    planned_distance_km = Column(Float, default=0)
    completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
    avg_speed = Column(Float, nullable=True)
    intervals = Column(String(1000), nullable=True)
    source = Column(String(64), nullable=True)
    external_activity_id = Column(String(128), nullable=True)


class IntegrationAccount(Base):
    __tablename__ = "integration_accounts"
    __table_args__ = (UniqueConstraint("user_id", "integration_type", name="uq_user_integration"),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    integration_type = Column(Enum(IntegrationType), nullable=False)
    external_user_id = Column(String(128), nullable=True)
    access_token = Column(String(1024), nullable=True)
    refresh_token = Column(String(1024), nullable=True)
    token_expires_at = Column(DateTime, nullable=True)
    oauth_state = Column(String(255), nullable=True)
    last_refresh_at = Column(DateTime, nullable=True)
    last_refresh_error = Column(String(1000), nullable=True)
    refresh_fail_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)


class ExternalActivity(Base):
    __tablename__ = "external_activities"
    __table_args__ = (UniqueConstraint("source", "external_activity_id", name="uq_external_activity"),)

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    source = Column(String(64), nullable=False)
    external_activity_id = Column(String(128), nullable=False)
    activity_date = Column(Date, nullable=False)
    modality = Column(Enum(Modality), nullable=False)
    distance_km = Column(Float, nullable=True)
    avg_speed = Column(Float, nullable=True)
    intervals = Column(String(1000), nullable=True)
    payload_json = Column(String(4000), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)