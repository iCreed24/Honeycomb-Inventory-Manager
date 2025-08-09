from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def read_inventory():
    return {"inventory": "Inventory list coming soon!"}
