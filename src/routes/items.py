from fastapi import APIRouter
from services import items_service
from models.item import Item

router =APIRouter(prefix="/items", tags=["items"])

@router.get("/")
def list_items():
    return items_service.list_items()

@router.post("/")
def create_item(item: Item):
    return items_service.create_item(item)