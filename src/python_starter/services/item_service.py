from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..db.models import Item
from ..schemas.item import ItemCreate, ItemRead


class ItemNotFoundError(Exception):
    def __init__(self, item_id: int) -> None:
        super().__init__(f"Item {item_id} not found")
        self.item_id = item_id


class ItemService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, data: ItemCreate) -> ItemRead:
        item = Item(name=data.name, price=data.price)
        self.session.add(item)
        await self.session.commit()
        await self.session.refresh(item)
        return ItemRead.model_validate(item)

    async def get(self, item_id: int) -> ItemRead:
        item = await self.session.get(Item, item_id)
        if item is None:
            raise ItemNotFoundError(item_id)
        return ItemRead.model_validate(item)

    async def list(self) -> list[ItemRead]:
        result = await self.session.execute(select(Item))
        items = result.scalars().all()
        return [ItemRead.model_validate(item) for item in items]
