from fastapi import FastAPI
from fastapi import HTTPException

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Calculator API"}


@app.get("/add")
def add(a: float, b: float):
    return {"operation": "add", "result": a + b}


@app.get("/subtract")
def subtract(a: float, b: float):
    return {"operation": "subtract", "result": a - b}


@app.get("/multiply")
def multiply(a: float, b: float):
    return {"operation": "multiply", "result": a * b}


@app.get("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")

    return {"operation": "divide", "result": a / b}
