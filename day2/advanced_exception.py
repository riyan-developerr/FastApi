from fastapi import FastAPI,HTTPException , Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

# i know about normal http exception but lets practice again

app = FastAPI()

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id not in db:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return {
#         db[user_id]
#     }

# creating custom exception for negative amount
# first create a custom class 
# then create a global error handler 
# finally call it wherever in the routes 


# =============================================================
class NegativeAmountError(Exception):
    def __init__(self,amount:int):
        self.amount = amount

# creating centralized error handler
@app.exception_handler(NegativeAmountError)
def NegativeAmountErrorHandler(request:Request, exc:NegativeAmountError):
    return JSONResponse(
        status_code=404,
        content={
            "message":f"Amount {exc.amount} cannot be negative"
        }
    )
    
@app.get("/users/{amount}")
def get_amount(amount:int):
    if amount < 0:
        raise NegativeAmountError(amount)
    return {
        "amount":amount
    }
# =============================================================
