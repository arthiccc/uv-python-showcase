"""
Example FastAPI Web Application

This demonstrates a simple REST API built with FastAPI,
managed entirely with UV.

Run with: uv run uvicorn main:app --reload
Or simply: uv run python main.py
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="UV Demo API",
    description="A sample API showcasing UV package management",
    version="1.0.0",
)


class Item(BaseModel):
    """A simple item model."""
    id: int
    name: str
    description: str | None = None
    price: float


# In-memory database
items_db: dict[int, Item] = {
    1: Item(id=1, name="Coffee", description="Fresh brewed coffee", price=3.99),
    2: Item(id=2, name="Tea", description="Green tea", price=2.99),
    3: Item(id=3, name="Water", description="Sparkling water", price=1.99),
}


@app.get("/")
async def root():
    """Root endpoint with API info."""
    return {
        "message": "Welcome to UV Demo API!",
        "docs": "/docs",
        "managed_by": "UV - The ultra-fast Python package manager",
    }


@app.get("/items")
async def list_items() -> list[Item]:
    """List all items."""
    return list(items_db.values())


@app.get("/items/{item_id}")
async def get_item(item_id: int) -> Item:
    """Get a specific item by ID."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]


@app.post("/items")
async def create_item(item: Item) -> Item:
    """Create a new item."""
    if item.id in items_db:
        raise HTTPException(status_code=400, detail="Item already exists")
    items_db[item.id] = item
    return item


@app.delete("/items/{item_id}")
async def delete_item(item_id: int) -> dict:
    """Delete an item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"message": "Item deleted"}


if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting UV Demo API...")
    print("📚 API Docs: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
