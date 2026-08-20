from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()
expenses = []

class Expense(BaseModel):
    title: str
    amount: float

# Step A: Class - just stores error info
class InvalidExpenseError(Exception):
    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message

# Step B: Handler - decides the response
@app.exception_handler(InvalidExpenseError)
def invalid_expense_handler(request: Request, exc: InvalidExpenseError):
    return JSONResponse(
        status_code=422,
        content={"field": exc.field, "error": exc.message}
    )

# Step C: Route - the actual rules
@app.post("/expenses")
def add_expense(expense: Expense):
    if expense.title == "":
        raise InvalidExpenseError(field="title", message="Title cannot be empty")

    if expense.amount == 0:
        raise InvalidExpenseError(field="amount", message="Amount cannot be zero")

    expenses.append(expense)
    return {"message": "Expense added", "data": expense}