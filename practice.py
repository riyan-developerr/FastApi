# from fastapi import FastAPI,Depends,HTTPException,status
# from jose import jwt,JWTError
# from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
# from datetime import datetime,timedelta,timezone
# from passlib.context import CryptContext

# # making an app
# app = FastAPI()

# # making jwt setup
# SECRET = "haki"
# ALGORITHM = "HS256"
# EXPIRY_TIME = 30

# # now setting up hashing
# pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")
# # Oauthsetup
# oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

# # fake db
# fake_db = {
#     "admin":{
#         "username":"admin",
#         "password":pwd_context.hash("1234")
#     }
# }

# # /helper functions

# def hashing(password:str):
#     return pwd_context.hash(password)

# # verify the password
# def verify_password(plain_password:str, hashed_password:str):
#     return pwd_context.verify(plain_password,hashed_password)

# def create_token(data:dict):
#     to_encrypt = data.copy()
#     exp = datetime.now(timezone.utc) + timedelta(minutes=EXPIRY_TIME)
#     to_encrypt.update({"exp":exp})
#     token = jwt.encode(to_encrypt,SECRET,algorithm=ALGORITHM)
#     return token

# # login OAuth2 
# @app.post("/login")
# def oauth(form_data:OAuth2PasswordRequestForm = Depends()):
#     # checking the username from the form
#     user = fake_db.get(form_data.username) 
#     if not user or not verify_password(form_data.password , user["password"]):
#         raise HTTPException(
#             status_code=400,
#             detail={"message":"Invalid username or password"}
#         )
#     access_token = create_token({
#         "sub":form_data.username
#     })

#     return {
#         "access_token":access_token,
#         "token_type":"bearer"
#     }
    
# # verify token
# def verify_token(token:str = Depends(oauth2_schema)):
#     try:
#         payload = jwt.decode(token , SECRET,algorithms=ALGORITHM)
#         username:str = payload.get("sub")
        
#         if not username:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail={"message":"Invalid or expired token"}
#             )
#         return username
#     except JWTError:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail={"message":"Invalid or expired token"}
#         )

# # secure route
# @app.get("/user_data")
# def get_data(user = Depends(verify_token)):
#     return {
#         "message":f"Welcome {user} you have access to the data"
#     }


# ===================================================================================================
# practicing how to upload file 
# ===================================================================================================

from fastapi import FastAPI,File,UploadFile,HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()
UPLOAD_DIR = "upload"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)
    
# step1 creating url
app.mount("/files",StaticFiles(directory=UPLOAD_DIR))

# step_2 creating post api 
@app.post("/upload_file")
def upload_file(file:UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR,filename)
    
    if not filename:
        raise HTTPException(
            status_code=400,
            detail="File not selected"
        )
    # creating a copy in our folder
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file , buffer)
        
    return {
        "message":"file uploaded successfully",
        "filename":filename,
        "url":f"http://127.0.0.1:8000/files/{filename}"
    }

@app.get("/file/{filename}")
def get_file(filename):
    file_path = os.path.join(UPLOAD_DIR,filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(     
            status_code=404,
            detail="File not exist"
        )
    return FileResponse(file_path)
    
@app.get("/")
def home():
    return {
        "message":"file api is working properly"
    }