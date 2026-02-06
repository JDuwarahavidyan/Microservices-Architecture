# Food Order App - Microservices

A simple microservices application for food ordering with event-driven architecture using RabbitMQ.

## Services

- **API Gateway** (Port 8000) - Single entry point for all requests
- **User Service** (Port 8001) - Handles user registration
- **Order Service** (Port 8002) - Manages food orders
- **Notification Service** - Consumes order events from RabbitMQ
- **RabbitMQ** (Port 5672, UI: 15672) - Message broker

## Quick Start

```bash
# Start all services
docker-compose up --build

# Stop all services
docker-compose down
```

## API Endpoints

### Register User

```bash
POST http://localhost:8000/register
Body: {"name": "John Doe"}
```

### Place Order

```bash
POST http://localhost:8000/order
Body: {"userId": 1, "orderId": 101, "item": "Pizza"}
```

## Tech Stack

- Python 3.11
- FastAPI
- RabbitMQ
- Docker
