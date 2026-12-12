from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="autopilot-fastapi-demo", version="1.0.0")

class ItemCreate(BaseModel):
    name: str = "Untitled"
    status: str = "ACTIVE"

_items: dict[int, dict] = {1: {"id": 1, "name": "AutoPilot FastAPI Item", "status": "ACTIVE"}}
_next_id = 2

@app.get("/")
def root():
    return {"service": "autopilot-fastapi-demo", "status": "UP", "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/api/hello")
def hello():
    return {"message": "Hello from AutoPilot FastAPI Demo!"}

@app.get("/api/status")
def status():
    return {"status": "UP", "itemsCount": len(_items), "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/health")
def health():
    return {"status": "UP"}

@app.get("/api/items")
def list_items():
    return list(_items.values())

@app.post("/api/items", status_code=201)
def create_item(payload: ItemCreate):
    global _next_id
    item_id = _next_id
    _next_id += 1
    item = {"id": item_id, "name": payload.name, "status": payload.status}
    _items[item_id] = item
    return item

@app.delete("/api/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    del _items[item_id]
