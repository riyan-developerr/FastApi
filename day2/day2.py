# Today we learned about CRUD operation it consist of 4 methods:
# get api (to see the data)
# post api (to add the data)
# put api (to update the data)
# delete api (to delete the data)

# i am going to create the backend apis of a basic app "Todo" using CRUD

# importing packages
from fastapi import FastAPI
from pydantic import BaseModel 

# ============================
# Lecture number 08
# ============================

app = FastAPI()
# empty list to store data
todo_data = []

# creating a model
# class Todo(BaseModel):
#     id:int
#     title:str
#     completed:bool

# # first we create get api
# @app.get("/users")
# def read_todos():
#     return todo_data

# # getting a single todo
# # mistake: I was writing only "todo_id",it was considered as string so i was not getting the answer
# # to solve that i have to write "todo_id:int"
# @app.get("/users/{todo_id}")
# def read_todo(todo_id:int):
#     for index,todo in enumerate(todo_data):
#         if todo.id == todo_id:
#             return todo_data[index]
#     return {"error":"Todo is not found!"}

# # now creating a post api
# @app.post("/users")
# def create_data(todo:Todo):
#     todo_data.append(todo)
#     return {
#         "message":"Todo is created successfully",
#         "data":todo
#     }
    
# # now creating api to update a specific todo
# @app.put("/users/{todo_id}")
# def update_data(todo_id:int , updated_todo:Todo):
#     # using loop to find the correct todo id
#     for index,todo in enumerate(todo_data):
#         if todo.id == todo_id:
#             todo_data[index] = updated_todo
#             return {
#                 "message":"todo updated successfully",
#                 "updated":updated_todo
#             }
#     return {
#         "error":"Todo was not found"
#     }
    
# # final component of crud delete api
# @app.delete("/users/{todo_id}")
# def delete_data(todo_id:int):
#     for index,todo in enumerate(todo_data):
#         if todo.id == todo_id:
#             todo_data.pop(index)
#             return {"message":"Todo deleted successfully"}
#     return {"error":"Todo was not found!"}


# ============================
# Lecture number 09
# ============================

# combination of path params / query params / body combo
Client_data=[]

class User(BaseModel):
    id:int
    name:str
    
    
@app.get("/users")
def read_data():
    return Client_data
    
@app.post("/users")
def create_user(user:User):
    Client_data.append(user)
    return {
        "message":"user created successfully",
        "data":user
    }
 
# now updating the data using combination of params and body 
@app.put("/users/{user_id}")
def update_user(user_id:int , user:User , notify:bool):
    if user_id < len(Client_data):
        Client_data[user_id] = user
    return {
        "message":"user is modified",
        "user":user,
        "notify":notify
    }
        