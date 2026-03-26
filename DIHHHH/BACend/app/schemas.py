from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BookingCreate(BaseModel):
    student_note: Optional[str]
    scheduled_for: Optional[datetime]

class BookingOut(BaseModel):
    token: str
    scheduled_for: Optional[datetime]
    created_at: datetime
    class Config:
        orm_mode = True

class WellnessResourceOut(BaseModel):
    id: int
    title: str
    lang: str
    type: str
    url: str
    notes: Optional[str]
    class Config:
        orm_mode = True

class ForumPostCreate(BaseModel):
    content: str

class ForumPostOut(BaseModel):
    id: int
    content: str
    created_at: datetime
    flagged: bool
    class Config:
        orm_mode = True

class ChatRequest(BaseModel):
    message: str
    context: Optional[str]

class ChatResponse(BaseModel):
    reply: str
