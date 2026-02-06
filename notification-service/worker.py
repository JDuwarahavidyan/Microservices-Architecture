import pika
import json
import time
import sys


def callback(ch, method, properties, body):
    event = json.loads(body)
    print(
        f"Notification: Order #{event['orderId']} placed for {event['item']} (user {event['userId']})"
    )


# Retry connection to RabbitMQ with exponential backoff
max_retries = 30
retry_delay = 2

for attempt in range(max_retries):
    try:
        print(
            f"Attempting to connect to RabbitMQ (attempt {attempt + 1}/{max_retries})..."
        )
        connection = pika.BlockingConnection(pika.ConnectionParameters(host="rabbitmq"))
        channel = connection.channel()
        channel.queue_declare(queue="order_created")
        print("Connected to RabbitMQ successfully!")
        break
    except Exception as e:
        print(f"Connection failed: {e}")
        if attempt < max_retries - 1:
            print(f"Retrying in {retry_delay} seconds...")
            time.sleep(retry_delay)
        else:
            print("Failed to connect to RabbitMQ after all retries. Exiting.")
            sys.exit(1)

channel.basic_consume(
    queue="order_created", on_message_callback=callback, auto_ack=True
)

print("Notification Service waiting for messages...")
channel.start_consuming()
