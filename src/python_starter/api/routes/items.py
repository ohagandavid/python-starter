from fastapi import APIRouter, HTTPException, status

from ...db.session import SessionDep
from ...schemas.item import ItemCreate, ItemRead
from ...services.item_service import ItemNotFoundError, ItemService

router = APIRouter(prefix="/items", tags=["items"])


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
async def create_item(data: ItemCreate, session: SessionDep) -> ItemRead:
    return await ItemService(session).create(data)


@router.get("", response_model=list[ItemRead])
async def list_items(session: SessionDep) -> list[ItemRead]:
    return await ItemService(session).list()


@router.get("/{item_id}", response_model=ItemRead)
async def get_item(item_id: int, session: SessionDep) -> ItemRead:
    try:
        return await ItemService(session).get(item_id)
    except ItemNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        ) from None
