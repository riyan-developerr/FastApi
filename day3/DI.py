# Dependency Injection:
# instead of creating logic inside the route/class we import it

from fastapi import FastAPI , Depends , Header,HTTPException

app = FastAPI()

# def user():
#     return {
#         "message":"user created",
#         "data":"Riyan"
#     }
    
# @app.get("/user_profile")
# def get_user(user = Depends(user)):
#     return user

#  NOW CREATING TOKEN VALIDATION
# with dependency

# def token_validation(authorization:str = Header(...)):
#     valid_token = "Bearer doremon123"
#     if authorization != valid_token:
#         raise HTTPException(
#             status_code=401,
#             detail={
#                 "message":"Unauthorized"
#             }
#         )
#     return True

# @app.get("/user_data")
# def checking_token(valid:bool = Depends(token_validation)):
#     return {
#         "message":"Authorized",
#         "data":{
#             "name":"Riyan",
#             "age":18
#         }
#     }

def token_validation(token: str = Header(None)):
    if token != "mysecret":
        raise HTTPException(
            status_code=401, 
            detail={"message": "Unauthorized"}
        )
    return {
        "user":"autorized user"
    }

@app.get("/user_data")
def get_user_data(user = Depends(token_validation)):
    return {
        "message": "Access Granted",
        "user": user
    }