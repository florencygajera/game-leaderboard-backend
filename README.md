# Game Leaderboard Backend

Production-grade FastAPI backend for real-time game leaderboards with PostgreSQL.

## Quick Start (Docker)

1. Copy env:
   ```bash
   cp .env.example .env
   ```

2. Start services:
   ```bash
   docker compose up -d
   ```

3. API ready at http://localhost:8000
   - Docs: http://localhost:8000/docs
   - Health: http://localhost:8000/health

## Test Endpoints

```bash
# Record score
curl -X POST "http://localhost:8000/api/scores/" \
  -H "Content-Type: application/json" \
  -d '{"username": "player1", "time": 45.2}'

# Leaderboard
curl "http://localhost:8000/api/leaderboard?limit=10"

# User rank
curl "http://localhost:8000/api/rank/player1"
```

## Local Dev (No Docker)

1. Create virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\\Scripts\\activate  # Windows
   ```

2. Install deps:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy .env and update DATABASE_URL

4. Run migrations:
   ```bash
   alembic upgrade head
   ```

5. Run server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

## Migrations

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Deployment

- **Render/Railway**: Use Dockerfile
- Set env vars from .env.example
- Railway: `docker compose up` works

## Features

- ✅ Async FastAPI + SQLModel + PostgreSQL
- ✅ Leaderboard w/ window functions
- ✅ User rank computation
- ✅ Rate limiting, validation, anti-cheat
- ✅ Alembic migrations
- ✅ Dockerized, production-ready
- ✅ Clean architecture, typed

## API Docs
Auto-generated at `/docs`

