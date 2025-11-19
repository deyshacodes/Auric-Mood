from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    name: str


class UserOut(BaseModel):
    id: int
    name: str

    # instead of orm_mode = True
    model_config = ConfigDict(from_attributes=True)


class MoodCreate(BaseModel):
    user_id: int
    mood_score: int
    mood_label: str
    note: Optional[str] = None


class MoodOut(BaseModel):
    id: int
    user_id: int
    mood_score: int
    mood_label: str
    note: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
