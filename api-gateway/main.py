from fastapi import FastAPI
from pydantic import BaseModel
import httpx

app = FastAPI()


class User(BaseModel):
    name: str


class Order(BaseModel):
    userId: int
    orderId: int
    item: str


@app.post("/register")
async def register(user: User):
    async with httpx.AsyncClient() as client:
        res = await client.post(
            "http://user-service:8001/users/register", json=user.dict()
        )
    return res.json()


@app.post("/order")
async def order_food(order: Order):
    async with httpx.AsyncClient() as client:
        res = await client.post("http://order-service:8002/orders/", json=order.dict())
    return res.json()
