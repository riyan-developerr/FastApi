from fastapi import FastAPI
import asyncio
import time

# async def home():
#     await asyncio.sleep(3)
#     return
app = FastAPI()

@app.get("/")
async def get_result():
    await asyncio.sleep(3)
    return {
        "message":"FastAPI with Async"
    }