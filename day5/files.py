# uploading files in fastapi
from fastapi import FastAPI , File, UploadFile , HTTPException
from fastapi.staticfiles import StaticFiles
import shutil
import os

app = FastAPI()

# step_1 create folder for files
UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)
    
# step 2 :static file set-up
# it creates a url
# URL: HTTP://127.0.0.1:8080/FILES/<FILENAME>
app.mount("/files", StaticFiles(directory=UPLOAD_DIR))

# step3:upload file api
@app.post("/uplaod")
def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR,filename)
    
    if not filename:
        raise HTTPException(
            status_code=400,
            detail="File not selected"
        )
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
        
        return{
            "message":"File Uploaded successfully",
            "filename":filename,
            "file_url":f"http://127.0.0.1:8000/files/{filename}"
        }
        
# Step 4:Get file url api
@app.get("/files/{filename}")
def get_file(filename:str):
    file_path = os.path.join(UPLOAD_DIR,filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="file not found"
        )
    return{
        "file_url":f"http://127.0.0.1:8000/files/{filename}"
    }
    
@app.get("/")
def home():
    return{
        "message":"file uploaded api running"
    }