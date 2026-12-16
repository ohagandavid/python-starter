import pytest

from python_starter.db.models import Item
from python_starter.schemas.item import ItemCreate
from python_starter.services.item_service import ItemNotFoundError, ItemService


async def test_create_and_get(session) -> None:
    created = await ItemService(session).create(ItemCreate(name="Widget", price=1.5))
    assert created.id == 1
    assert created.name == "Widget"


async def test_get_missing_raises(session) -> None:
    with pytest.raises(ItemNotFoundError):
        await ItemService(session).get(999)


async def test_list_empty_and_populated(session) -> None:
    assert await ItemService(session).list() == []
    session.add(Item(name="A", price=1.0))
    await session.commit()
    assert len(await ItemService(session).list()) == 1
