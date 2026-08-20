# response Model:
# we use it to "hide sensitive data" from the client(end user) e.g: password

# request model vs response model:
# in request take data an input from user and in response we send data from backend to the user

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# creating request and response model
class User(BaseModel):
    name:str
    age:int
    password:str
    
class UserResponse(BaseModel):
    name:str
    age:int
    city:str
    
@app.get("/users" , response_model=UserResponse)
def get_user():
    return {
        "name":"Riyan",
        "age":18,
        "city":"faisalabad",
        "password":"123456"
    }