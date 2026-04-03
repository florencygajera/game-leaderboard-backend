from sqlalchemy import select, func, desc
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import and_
from typing import List, Optional
from . import models, schemas, database

async def get_user_by_username(db: AsyncSession, username: str) -> Optional[models.User]:
    result = await db.exec(select(models.User).where(models.User.username == username))
    return result.first()

async def create_user(db: AsyncSession, username: str) -> models.User:
    user = models.User(username=username)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def create_score(db: AsyncSession, user_id: int, time: float) -> models.Score:
    score = models.Score(user_id=user_id, time=time)
    db.add(score)
    await db.commit()
    await db.refresh(score)
    return score

async def record_race_result(db: AsyncSession, username: str, time: float) -> schemas.ScoreResponse:
    # Get or create user
    user = await get_user_by_username(db, username)
    if not user:
        user = await create_user(db, username)
    
    # Basic anti-cheat: no score better than user's best by >90%
    best_time_stmt = select(func.min(models.Score.time)).where(models.Score.user_id == user.id)
    best_time_result = await db.exec(best_time_stmt)
    best_time = best_time_result.scalar_one_or_none()
    if best_time and time < best_time * 0.1:
        raise ValueError("Suspicious time improvement")
    
    score = await create_score(db, user.id, time)
    return schemas.ScoreResponse(
        username=user.username,
        time=score.time,
        created_at=score.created_at
    )

async def get_leaderboard(db: AsyncSession, limit: int = 100) -> List[schemas.LeaderboardResponse]:
    # Optimized leaderboard with window function
    stmt = select(
        func.row_number().over(order_by=asc(models.Score.time)).label("rank"),
        models.User.username,
        models.Score.time,
        models.Score.created_at
    ).select_from(
        models.Score.join(models.User)
    ).order_by(
        models.Score.time.asc()
    ).limit(limit)
    
    from sqlalchemy import asc
    result = await db.exec(stmt)
    return [
        schemas.LeaderboardResponse(**row._mapping) for row in result
    ]

async def get_user_rank(db: AsyncSession, username: str) -> Optional[schemas.UserRankResponse]:
    user = await get_user_by_username(db, username)
    if not user:
        return None
    
    count_stmt = select(func.count()).select_from(models.Score).where(models.Score.user_id == user.id)
    total_scores = await db.exec(count_stmt)
    total_scores = total_scores.scalar_one()
    
    # Get rank using window function
    rank_stmt = select(
        func.dense_rank().over(order_by=asc(models.Score.time)).label("rank")
    ).select_from(
        models.Score.join(models.User, models.Score.user_id == models.User.id)
    ).where(
        models.User.username == username
    ).order_by(
        models.Score.time.asc()
    ).limit(1)
    
    rank_result = await db.exec(rank_stmt)
    rank = rank_result.scalar_one()
    
    return schemas.UserRankResponse(
        username=username,
        rank=rank,
        total_scores=total_scores
    )

