# # today we will learn about authentication and create login page for users yeah

# # AUTHENTICATION : user ko verify karna 

# # JWT : Json Web Token (it is a token that is generated when a user logs in,this token 
# # contains users information ,secret signature . and details about what permissions user
# # have so when they login again we can verify them)

# import packages
from fastapi import FastAPI,Depends,HTTPException,Header
from datetime import datetime,timedelta,timezone
from jose import jwt

# app = FastAPI()

# SECRET_KEY = "conquerorhaki"
# ALGORITHM = "HS256"

# def create_token(data:dict):
#     to_encode = data.copy()
#     exp = datetime.now(timezone.utc) + timedelta(minutes=30)
#     to_encode.update({
#         "exp":exp
#     })
#     token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
#     return token

# # user log in
# @app.post("/login")
# def login(username:str , password:str):
#     if username != "riyan" or password != "12345":
#         raise HTTPException(
#             status_code=401,
#             detail={"message":"username or password is invalid!"}
#         )
#     token = create_token({
#         "sub":username
#     })
#     return {
#         "access_token":token
#     }
    
# def verify_token(token:str = Header(None)):
#     try:
#         payload = jwt.decode(token, SECRET_KEY,algorithms=[ALGORITHM])
#         return payload
#     except:
#         raise HTTPException(
#             status_code=401,
#             detail="Invalid or expired token"
#         )

# @app.get("/secure")
# def secure_data(user = Depends(verify_token)):
#     return {
#         "message":"Secure data accessed",
#         "user":user
#     }

# ==================================================================================

# create token

app = FastAPI()

SECRET = "HAKIUSER"
ALGORITHM = "HS256"

def create_token(data:dict):
    to_encrypt = data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=10)
    to_encrypt.update({
        "exp":expiry
    })
    # now creating the token 
    token = jwt.encode(to_encrypt,SECRET,algorithm=ALGORITHM)
    return token

# user log in
@app.post("/login")
def login(username:str , password:str):
    # validation
    if username != "haki" or password != "1234":
        raise HTTPException(
            status_code=401,
            detail={"message":"Invalid user"}
        )
    token = create_token({
        "sub":username
    })
    
    return {
        "access_token":token
    }
    
# now verigy the token 
def verify_token(token:str = Header(None)):
    try:
        payload = jwt.decode(token , SECRET, algorithms=ALGORITHM)
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired Token"
        )
        
# secure route for user
@app.get("/secure")
def secure(user = Depends(verify_token)):
    return {
        "message":"secure data access",
        "user":user
    }