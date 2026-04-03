from fastapi import Depends, HTTPException, Request, status
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from .database import get_db, AsyncSession
from .crud import get_user_by_username

# Rate limiter
limiter = Limiter(key_func=get_remote_address)

async def get_current_user(request: Request, db: AsyncSession = Depends(get_db), username: str = None) -> str:
    """Optional user validation"""
    if username:
        user = await get_user_by_username(db, username)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
    return username

def rate_limit_limiter(request: Request):
    return limiter(request)

