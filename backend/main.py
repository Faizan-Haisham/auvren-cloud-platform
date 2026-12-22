import os
from dotenv import load_dotenv
import json
import boto3
from fastapi.responses import RedirectResponse
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pathlib import Path
from uuid import uuid4

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-southeast-2")
QUEUE_URL = os.getenv("SQS_QUEUE_URL")
BUCKET = os.getenv("S3_BUCKET_NAME")

app = FastAPI(title="AUVREN API")
sqs = boto3.client("sqs", region_name=AWS_REGION)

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

    order_id = str(uuid4())

    message = {
        "order_id": order_id,
        "customer": order.name,
        "email": order.email,
        "items": [item.model_dump() for item in order.items],
        "total": total
    }

    try:
        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps(message)
        )
    except Exception:
        raise HTTPException(503, "Order queue unavailable")

    return {
        "order_id": order_id,
        "status": "queued",
        "total": total,
        "message": "Order submitted successfully"
    }


frontend = Path(__file__).resolve().parent.parent / "frontend"

s3 = boto3.client("s3", region_name=AWS_REGION)


ALLOWED_IMAGES = {
    "abstract.webp",
    "events.jpg",
    "hero.webp",
    "nature.webp",
    "portrait.jpg",
    "skyline.webp",
    "street.webp",
    "travel.webp"
}


@app.get("/assets/images/{filename}")
def get_image(filename: str):
    if filename not in ALLOWED_IMAGES:
        raise HTTPException(404, "Image not found")

    url = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": BUCKET, "Key": filename},
        ExpiresIn=900
    )

    return RedirectResponse(
        url,
        headers={"Cache-Control": "no-store"}
    )


app.mount("/", StaticFiles(directory=frontend, html=True))
