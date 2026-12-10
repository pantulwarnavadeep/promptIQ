.PHONY: up down api test lint fmt migrate web

up:        ; docker compose up -d db redis
down:      ; docker compose down
api:       ; cd backend && uvicorn app.main:app --reload
test:      ; cd backend && pytest -q
lint:      ; cd backend && ruff check . && mypy app
fmt:       ; cd backend && ruff format .
migrate:   ; cd backend && alembic upgrade head
web:       ; cd frontend && npm run dev
