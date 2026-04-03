from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Index

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True, max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship
    scores: list["Score"] = Relationship(back_populates="user")

class Score(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    time: float = Field()  # seconds
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship
    user: User = Relationship(back_populates="scores")

# Indexes for performance
Index("ix_scores_time", Score.time)
Index("ix_scores_created_at", Score.created_at.desc())
Index("ix_scores_user_time", Score.user_id, Score.time)

