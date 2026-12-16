import pytest
from pydantic import ValidationError

from python_starter.schemas.item import ItemCreate, ItemRead


def test_item_create_valid() -> None:
    item = ItemCreate(name="Widget", price=9.99)
    assert item.name == "Widget"
    assert item.price == 9.99


def test_item_create_empty_name_rejected() -> None:
    with pytest.raises(ValidationError):
        ItemCreate(name="", price=1.0)


def test_item_create_negative_price_rejected() -> None:
    with pytest.raises(ValidationError):
        ItemCreate(name="Widget", price=-1.0)


def test_item_read_from_orm_attributes() -> None:
    obj = type("Item", (), {"id": 1, "name": "W", "price": 2.5})()
    item = ItemRead.model_validate(obj)
    assert item.id == 1
    assert item.name == "W"
