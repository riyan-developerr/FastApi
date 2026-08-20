from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# # home route
# @app.get("/")
# def home():
#     return {"message":"Riyan Ahmed with conquerors HAKI",
#             "Goal": "i will achieve financial freedom before my graduation Inshallah"}

# # goals route
# @app.get("/goals")
# def Goals():
#     return {
#         "goals":["financial freedom" , "Six pack abs","BW"]
#     }
    
# # about route
# @app.get("/about")
# def About():
#     return {
#         "name":"Riyan",
#         "age": 18,
#         "education":"Bachelors from GIKI in AI",
#         "is_financial_freedom":False
#     }

# =================================
# Lecture number # 4
# =================================

# path parameter is a variable part of url used to get a specific item\
# this concept also highlights the data validation of fastapi
# we can also add data type validation (e.g: int,bool,str etc)

# @app.get("/users/{user_id}")
# def user_id(user_id:bool):
#     return {
#         "user_id":user_id
#     }


# =================================
# Lecture number # 5
# =================================

# we are going to learn "query parameters"
# default parameters so if we do not enter any value we do not get error
# They are additional info at the end or url (?...)

# @app.get("/users")
# def query_prams(name:str = "Riyan" , age:int = 18):
#     return {
#         "name":name,
#         "age":age
#     }

# =================================
# Lecture number # 6
# =================================
# learning how to create a Post request
# we can test post/put/delete in docs not browser
# in post we take input from user and take it to backend
# while in get we only fetch data from backend (no modification)
# first we import baseModel from pydantic (use pydantic for data validation)

# class User(BaseModel):
#     name:str
#     age:int

# @app.post("/create-user")
# def create_user(user:User):
#     return {
#         "message":"User Created",
#         "data":user
#     }


# =================================
# Lecture number # 7
# =================================
# pydantic model => used for data validation
# schema => structured format for data input using pydantic model
# nested model => using one class(baseModel) inside another 

class Address(BaseModel):
    city:str
    street_no:int
    postal_code:int
    
class User(BaseModel):
    name:str
    email:str
    age:int
    address:Address

# creating a home route
@app.get("/")
def Home():
    return {
        "message":"Welcome to day 1 learning of Fastapi"
    }
    
@app.get("/about")
def About(name:str):
    return {
        "message":f"Welcome {name} to Riyan's domain of FastApi"
    }
    
# creating a route 
@app.post("/create_user")
def create_user(user:User):
    return user