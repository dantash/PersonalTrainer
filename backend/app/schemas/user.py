from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    email: str
    password: str = Field(min_length=6)


class UserOut(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True


class ProfileUpdate(BaseModel):
    height_cm: float
    weight_kg: float
    age: int
    training_days: list[str]
    long_training_days: list[str]
    latest_race_modality: str
    latest_race_performance: str