from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from ..dependencies import rate_limit_limiter, get_current_user
from ..database import get_db
from .. import schemas, crud

router = APIRouter(prefix="/api", tags=["api"])

@router.post("/scores/", response_model=schemas.ScoreResponse, status_code=201)
async def record_score(
    score: schemas.ScoreCreate,
    request: Request,
    db: AsyncSession = Depends(get_db),
    limiter=Depends(rate_limit_limiter)
):
    """
    Record a race result. Creates user if not exists.
    Rate limited to 10/min per IP.
    """
    try:
        result = await crud.record_race_result(db, score.username, score.time)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/leaderboard", response_model=List[schemas.LeaderboardResponse])
async def get_leaderboard(
    limit: int = Query(100, ge=1, le=1000),
    db: AsyncSession = Depends(get_db)
):
    """
    Get top leaderboard results.
    """
    return await crud.get_leaderboard(db, limit)

@router.get("/rank/{username}", response_model=schemas.UserRankResponse)
async def get_user_rank(
    username: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Get user's current rank and score count.
    """
    rank_info = await crud.get_user_rank(db, username)
    if not rank_info:
        raise HTTPException(status_code=404, detail="User not found")
    return rank_info

