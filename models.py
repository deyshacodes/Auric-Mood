# models.py
from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base  # use Base from database.py


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

    # User has many moods
    moods = relationship("MoodEntry", back_populates="user")


class MoodEntry(Base):
    __tablename__ = "mood_entries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    mood_score = Column(Integer, index=True)      # 0–10
    mood_label = Column(String, index=True)       # e.g. "glowing", "tired"
    note = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # MoodEntry belongs to a user
    user = relationship("User", back_populates="moods")
