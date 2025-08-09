from fastapi import FastAPI
from app.routes import inventory, vendors

app = FastAPI(title="Honeycomb Inventory Manager")

app.include_router(inventory.router, prefix="/inventory", tags=["inventory"])
# app.include_router(vendors.router, prefix="/vendors", tags=["vendors"])


@app.get("/")
async def root():
    return {"message": "Honeycomb Inventory Manager API is running!"}
