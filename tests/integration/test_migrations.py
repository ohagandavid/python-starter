from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect

from python_starter.core.config import get_settings


def test_upgrade_head_creates_items_table(tmp_path: Path) -> None:
    cfg = Config("alembic.ini")
    cfg.set_main_option(
        "sqlalchemy.url", f"sqlite+aiosqlite:///{tmp_path / 'migrated.db'}"
    )
    command.upgrade(cfg, "head")
    engine = create_engine(f"sqlite:///{tmp_path / 'migrated.db'}")
    inspector = inspect(engine)
    assert "items" in inspector.get_table_names()
    assert {c["name"] for c in inspector.get_columns("items")} == {
        "id",
        "name",
        "price",
    }
    engine.dispose()


def test_percent_encoded_url_from_settings(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setenv(
        "DATABASE_URL",
        f"sqlite+aiosqlite:///{tmp_path / 'm%40igrated.db'}",
    )
    get_settings.cache_clear()
    try:
        cfg = Config("alembic.ini")
        command.upgrade(cfg, "head")
    finally:
        get_settings.cache_clear()
    assert (tmp_path / "m@igrated.db").exists()
