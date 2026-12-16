from python_starter.db.base import Base
from python_starter.db.models import Item
from python_starter.db.session import create_engine, create_session_factory


async def test_create_tables_and_roundtrip(tmp_path) -> None:
    engine = create_engine(f"sqlite+aiosqlite:///{tmp_path / 'test.db'}")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    factory = create_session_factory(engine)
    async with factory() as session:
        session.add(Item(name="Widget", price=9.99))
        await session.commit()
    async with factory() as session:
        item = await session.get(Item, 1)
        assert item is not None
        assert item.name == "Widget"
        assert item.price == 9.99
    await engine.dispose()
