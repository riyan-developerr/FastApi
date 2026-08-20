from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import Settings

app = FastAPI()
origins = Settings.ORIGINS

# This is the code to connect the frontend to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, # allow frontends
    allow_credentials=True,
    allow_methods=["*"],    # GET,PUT,POST,DELETE
    allow_headers=["*"]   
)
@app.get("/")
def home():
    return {
        "message":"Backend API Connected"
    }