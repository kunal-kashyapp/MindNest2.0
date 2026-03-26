from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, func
from .db import Base

class Booking(Base):
    __tablename__ = 'bookings'
    id = Column(Integer, primary_key=True, index=True)
    token = Column(String, unique=True, index=True)
    student_note = Column(Text, nullable=True)
    scheduled_for = Column(DateTime, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    anonymized = Column(Boolean, default=True)

class WellnessResource(Base):
    __tablename__ = 'wellness_resources'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    lang = Column(String(10), default='en')
    type = Column(String(50))
    url = Column(String(1024))
    notes = Column(Text, nullable=True)

class ForumPost(Base):
    __tablename__ = 'forum_posts'
    id = Column(Integer, primary_key=True, index=True)
    author_token = Column(String(128), index=True)
    content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    flagged = Column(Boolean, default=False)

class ForumModeration(Base):
    __tablename__ = 'forum_moderation'
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer)
    action = Column(String(50))
    reason = Column(Text)
    moderator = Column(String(128), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class InteractionLog(Base):
    __tablename__ = 'interaction_logs'
    id = Column(Integer, primary_key=True)
    kind = Column(String(50))
    meta = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
