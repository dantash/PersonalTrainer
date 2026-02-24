from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

    height_cm = Column(Float, nullable=True)
    weight_kg = Column(Float, nullable=True)
    age = Column(Integer, nullable=True)
    training_days = Column(String(255), nullable=True)
    long_training_days = Column(String(255), nullable=True)
    latest_race_modality = Column(String(64), nullable=True)
    latest_race_performance = Column(String(255), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)