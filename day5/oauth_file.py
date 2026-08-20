
from fastapi import FastAPI,File,UploadFile,HTTPException,Depends
from jose import jwt,JWTError
from fastapi.responses import FileResponse
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()

# ==================================================================
# part of validation
#JWT Config
SECRET_KEY = "mysecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES= 30

#pASSWORD hASHING SETUP
pwd_context = CryptContext(schemes=["bcrypt"],deprecated="auto")
#OauthSetup
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

#Dummy user DB
fake_user_db = {
    "riyan":{
        "username":"riyan",
        "hashed_password":pwd_context.hash("1234")
    }
}

#Hash Password
def hash_password(password:str):
    return pwd_context.hash(password)

#verify Password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

#Create Token
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })
    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return token

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_user_db.get(form_data.username)
    if not user or not verify_password(form_data.password,user["hashed_password"]):
        raise HTTPException(
            status_code=400,
            detail="Invalid username or password"
        )
    access_token = create_token({"sub":form_data.username})

    return {
        "access_token":access_token,
        "token_type":"bearer"
    }

#Token Varify
def verify_token(token: str = Depends(oauth2_schema)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return username

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

# ==================================================================

# Part of Uploading image
UPLOAD_DIR = "upload"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)
    
# step1 creating url
app.mount("/files",StaticFiles(directory=UPLOAD_DIR))

# step_2 creating post api 
@app.post("/upload_file")
def upload_file(file:UploadFile = File(...) , user = Depends(verify_token)):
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
def get_file(filename , user = Depends(verify_token)):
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