from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pathlib import Path
from uuid import uuid4

app = FastAPI(title="AUVREN API")

PRICES = {
    1: 5000,
    2: 8000,
    3: 15000,
    4: 2500,
    5: 2000,
    6: 2500
}


class OrderItem(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=100)


class Order(BaseModel):
    name: str = Field(min_length=1)
    email: str = Field(min_length=3)
    items: list[OrderItem] = Field(min_length=1)


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.post("/api/orders")
def create_order(order: Order):

    total = 0

    for item in order.items:
        if item.product_id not in PRICES:
            raise HTTPException(400, "Invalid product")

        total += PRICES[item.product_id] * item.quantity

    return {
        "order_id": str(uuid4()),
        "status": "simulated",
        "total": total,
        "message": "Demo order received successfully"
    }


frontend = Path(__file__).resolve().parent.parent / "frontend"

app.mount("/", StaticFiles(directory=frontend, html=True))
