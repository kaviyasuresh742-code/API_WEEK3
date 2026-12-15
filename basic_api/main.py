
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()


# GET /greet endpoint
@app.get("/greet")
def greet():
    return {
        "message": "Hello! Welcome to FastAPI"
    }


# Sample items
items = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mouse", "price": 500},
    {"id": 3, "name": "Keyboard", "price": 1500}
]


# GET /items endpoint
@app.get("/items")
def get_items():
    return items
