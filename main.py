from fastapi import FastAPI
from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int

app = FastAPI()

@app.get("/")
def home():
    return {
        "message":"testing home route"
    }
    
@app.post("/user")
def create_user(user:User):
    return {
        "message":"user created"
    }