from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str

@app.post("/users/register")
def register_user(user: User):
    return {
        "message": "User registered", 
        "user": {
                "id": 1, 
                "name": user.name
            }
        }
