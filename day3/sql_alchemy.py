from sqlalchemy import create_engine,Integer,Column,String
from sqlalchemy.orm import sessionmaker,Session,declarative_base
from fastapi import FastAPI,Depends

app = FastAPI()

# first create the road which is the engine to create connection to db

database_url = "sqlite:///./test.db"

engine = create_engine(
    database_url,
    connect_args={"check_same_thread":False}
)

# now creating a session

local_session = sessionmaker(bind=engine)

# creating base for our model
Base = declarative_base()

# model for our database table
class Todos(Base):
    __tablename__ = "todos"
    
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    completed = Column(String)

Base.metadata.create_all(bind=engine)

# creating a dependency
def connect_db():
    try:
        db = local_session()
        yield db
    finally:
        db.close()
        
# creating a post api
@app.post("/create_todo")
def create_todo(title:str,db:Session = Depends(connect_db)):
    # creating a varaible to store data
    todo = Todos(title=title,completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message":"Todo added successfully",
        "data":todo
    }
