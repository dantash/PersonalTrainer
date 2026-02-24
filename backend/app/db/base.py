from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    pass


def get_user_by_email(db: Session, email: str):
    from app.models.user import User

    return db.query(User).filter(User.email == email).first()