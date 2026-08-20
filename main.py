from fastapi import FastAPI
import requests 

# simple way to get data from third party apis
# response = requests.get("https://jsonplaceholder.typicode.com/posts")
# data = response.json()
# print(data)

app = FastAPI()

@app.get("/info")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json()
    return {
        "message":"data",
        "data":data
    }