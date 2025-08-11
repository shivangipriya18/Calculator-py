from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()


def calculator(num1: float, num2: float, operation: str) -> float:
    operation = operation.lower()
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 == 0:
            raise ValueError("Division by zero is not allowed")
        return num1 / num2
    else:
        raise ValueError("Invalid operation. Use add, subtract, multiply, divide.")

@app.get("/calculate")
def calculate(num1: float, num2: float, operation: str):
    try:
        result = calculator(num1, num2, operation)
        return {
            "num1": num1,
            "num2": num2,
            "operation": operation.lower(),
            "result": result
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

if _name_ == "_main_":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)