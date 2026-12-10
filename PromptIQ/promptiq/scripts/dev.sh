#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f .env ] || cp .env.example .env
docker compose up -d db redis
cd backend
[ -d .venv ] || python -m venv .venv
source .venv/bin/activate
pip install -q -e ".[dev]"
alembic upgrade head || echo "(no migrations yet: run 'alembic revision --autogenerate -m init')"
uvicorn app.main:app --reload
