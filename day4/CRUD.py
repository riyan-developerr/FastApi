# first we will create the connection then we will create the CRUD apis
from sqlalchemy import create_engine,Integer,String,Column
from sqlalchemy.orm import declarative_base,sessionmaker,Session
from fastapi import FastAPI,Depends,HTTPException

app = FastAPI()
# the path where we will create db file
db_url = "sqlite:///./todos.db"

# creating engine for connection
engine = create_engine(
    db_url,
    connect_args={"check_same_thread":False}
)
# session to talk to db and make changes
local_session = sessionmaker(bind=engine)

Base = declarative_base()
# model for making table and validating dependency
class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    completed = Column(String)
    
# it will create the database
Base.metadata.create_all(bind=engine)

# making dependency function so every route can connect to this db
def connect_db():
    try:
        db = local_session()
        yield db
    finally:
        db.close()
        
# successfully created 
# time for crud operations

@app.post("/todos")
def create_todo(title:str , db:Session = Depends(connect_db)):
    todo = Todo(title=title , completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message":"todo created successfully",
        "todo":todo
    }
    
# now creating get api
@app.get("/todos")
def get_todos(db:Session = Depends(connect_db)):
    # creting an object to get all the data from db
    todos = db.query(Todo).all()
    return todos

# if we want one todo then what?
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int , db:Session = Depends(connect_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    # error handling
    if not todo:
        raise HTTPException(status_code=404 , detail="todo not found")
    return todo

# now updating the todo 
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int , title:str , db:Session = Depends(connect_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404 , detail="todo not found")
    
    todo.title = title  
    todo.completed = "True"
    db.commit()
    db.refresh(todo)
    return {
        "message":"todo updated successfully",
        "data":todo
    }
    
# creating DELETE API
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int , db:Session = Depends(connect_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    
    if not todo:
        raise HTTPException(status_code=404 , detail="TODO not found")
    
    db.delete(todo)
    db.commit()
    
    return {
        "message":"TODO DELETED SUCCESSFULLY"
    }