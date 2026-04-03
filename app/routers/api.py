from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from ..dependencies import rate_limit_limiter
from ..database import get_db
from .. import schemas, crud

router = APIRouter(prefix="/api", tags=["api"])

@router
