from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class ScoreCreate(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)
    time: float = Field(..., gt=0.1, lt=3600.0)  # Realistic race times: 0.1s to 1hr
    
    @validator("time")
    def time_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Time must be positive")
        return v

class ScoreResponse(BaseModel):
    username: str
    time: float
    created_at: datetime
    
    class Config:
        from_attributes = True

class LeaderboardResponse(BaseModel):
    rank: int
    username: str
    time: float
    created_at: datetime

class UserRankResponse(BaseModel):
    username: str
    rank: int
    total_scores: int

class ErrorResponse(BaseModel):
    detail: str

