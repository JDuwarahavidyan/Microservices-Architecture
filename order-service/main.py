from fastapi import FastAPI
import pika
from pydantic import BaseModel
import json
import time

app = FastAPI()


class Order(BaseModel):
    userId: int
    orderId: int
    item: str


def publish_order_created_event(message: dict):
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters(host="rabbitmq"))

        channel = connection.channel()

        channel.queue_declare(queue="order_created")

        channel.basic_publish(
            exchange="", routing_key="order_created", body=json.dumps(message)
        )

        connection.close()
    except Exception as e:
        print(f"Error publishing event: {e}")
        # Continue even if RabbitMQ is not available


@app.post("/orders/")
def create_order(order: Order):
    event = {
        "event": "ORDER_CREATED",
        "orderId": order.orderId,
        "userId": order.userId,
        "item": order.item,
    }

    publish_order_created_event(event)

    return {"message": "Order created", "order": event}
