import uvicorn
from fastapi import FastAPI

from .api.routes import api_router
from .core.config import Settings, get_settings
from .db.session import create_engine, create_session_factory


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved = settings or get_settings()
    app = FastAPI(title=resolved.app_name)
    engine = create_engine(resolved.database_url)
    app.state.engine = engine
    app.state.session_factory = create_session_factory(engine)
    app.include_router(api_router)
    return app


def main() -> None:
    uvicorn.run(
        "python_starter.main:create_app",
        factory=True,
        host="127.0.0.1",
        port=8000,
    )
