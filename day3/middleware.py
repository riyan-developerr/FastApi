from fastapi import FastAPI,middleware,Request
import time

app = FastAPI()

@app.middleware("http")
async def middleware_flow(request:Request,call_next):
    start_time = time.time()
    # print("request received")
    response = await call_next(request)
    processed_time = time.time() - start_time
    
    print(f"path:{request.url.path} | Time:{processed_time} ")
    
    return response

@app.get("/")
def testing():
    return {
        "message":"hello"
    }