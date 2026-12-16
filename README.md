# Python Starter

Async FastAPI starter using a layered `api -> services -> db` architecture.
It uses `uv` for dependency management, pydantic-settings for configuration,
async SQLAlchemy with Alembic migrations, and strict tooling (pytest, Ruff,
mypy).

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Install

```bash
uv sync
```

## Configure

```bash
cp .env.example .env
```

Edit `.env` as needed. See `.env.example` for the available variables and the
PostgreSQL connection example. Without a `DATABASE_URL`, the app defaults to
`sqlite+aiosqlite:///./python_starter.db`.

## Migrate

```bash
uv run alembic upgrade head
```

## Run

```bash
uv run python-starter
```

This serves the app at `http://127.0.0.1:8000`.

Alternatively, run Uvicorn directly with reload:

```bash
uv run uvicorn "python_starter.main:create_app" --factory --reload
```

## Test

```bash
uv run pytest
```

## Lint, Format, and Type Check

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
```

Run `uv run ruff format .` to apply formatting automatically.

## Project Tree

```text
.
├── alembic.ini
├── migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions
│       └── 0001_create_items_table.py
├── src
│   └── python_starter
│       ├── api
│       │   └── routes
│       ├── core
│       │   └── config.py
│       ├── db
│       │   ├── base.py
│       │   ├── models
│       │   └── session.py
│       ├── schemas
│       ├── services
│       └── main.py
└── tests
    ├── unit
    └── integration
```
