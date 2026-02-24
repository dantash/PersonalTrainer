from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    height: Optional[float] = None
    weight: Optional[float] = None
    age: Optional[int] = None
    training_preferences: Optional[str] = None

class UserUpdate(BaseModel):
    height: Optional[float] = None
    weight: Optional[float] = None
    age: Optional[int] = None
    training_preferences: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    height: Optional[float] = None
    weight: Optional[float] = None
    age: Optional[int] = None
    training_preferences: Optional[str] = None

    class Config:
        orm_mode = True