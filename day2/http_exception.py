# http exception:
# iska matlab hay kay agar koi error ajai to hum usko elegently handle kar pain

# what are http status codes?
# they show the responses of apis like 200 , 201 , 404 etc

# why we need custom response?
# it helps to maintain consistency and improves the quality of response e.g: add status code

from fastapi import FastAPI,status , HTTPException

app = FastAPI()

@app.get("/users", status_code=status.HTTP_200_OK)
def get_users():
    return {
        "status":"succeed",
        "message":"user fetched",
        "data":{
            "name":"Riyan",
            "age":18         
        }
    }

@app.get("/users/{user_id}")
def get_user(user_id:int):
    # creating error handling using http exception
    if user_id == 0:
        raise HTTPException(
            status_code=404,
            detail="user not found"
        )
    return {
        "status":status.HTTP_200_OK,
        "message":"user fetched",
        "data":{
            "name":"Riyan",
            "age":18
        }
    }
