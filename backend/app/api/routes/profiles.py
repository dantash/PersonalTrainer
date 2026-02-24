from fastapi import APIRouter, HTTPException
from app.schemas.user import UserProfileCreate, UserProfileUpdate, UserProfile
from app.models.user import User
from app.db.session import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/profiles/", response_model=UserProfile)
def create_profile(profile: UserProfileCreate, db: Session = next(get_db())):
    db_user = User(**profile.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/profiles/{user_id}", response_model=UserProfile)
def get_profile(user_id: int, db: Session = next(get_db())):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.put("/profiles/{user_id}", response_model=UserProfile)
def update_profile(user_id: int, profile: UserProfileUpdate, db: Session = next(get_db())):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    for key, value in profile.dict(exclude_unset=True).items():
        setattr(db_user, key, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user