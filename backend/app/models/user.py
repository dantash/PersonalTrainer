from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    height = Column(Float)
    weight = Column(Float)
    age = Column(Integer)
    training_preferences = Column(String)  # e.g., "strength", "cardio", etc.

    def __repr__(self):
        return f"<User(username={self.username}, email={self.email}, height={self.height}, weight={self.weight}, age={self.age})>"