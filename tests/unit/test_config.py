from python_starter.core.config import Settings, get_settings


def test_settings_defaults() -> None:
    s = Settings(_env_file=None)
    assert s.app_name == "My Python Application"
    assert s.environment == "development"
    assert s.database_url.startswith("sqlite+aiosqlite://")


def test_settings_from_env(monkeypatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql+asyncpg://u:p@localhost/db")
    s = Settings(_env_file=None)
    assert s.database_url == "postgresql+asyncpg://u:p@localhost/db"


def test_get_settings_returns_settings() -> None:
    assert isinstance(get_settings(), Settings)


def test_package_exports() -> None:
    import python_starter

    assert hasattr(python_starter, "create_app")
    assert hasattr(python_starter, "main")
