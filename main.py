from fastapi import FastAPI
import requests 
from bs4 import BeautifulSoup

# # simple way to get data from third party apis
# # response = requests.get("https://jsonplaceholder.typicode.com/posts")
# # data = response.json()
# # print(data)

# # url = "..."
# # response = requests.get(url)
# # soup = BeautifulSoup(requests.text , "html.parser")


app = FastAPI()

@app.get("/web_crawling")
def get_posts():
    url = "https://www.geo.tv/"
    response = requests.get(url)
    
    soup = BeautifulSoup(response.text , "html.parser")
    
    title = []
    
    for item in soup.find_all("a",class_="open-section"):
        title.append(item.text)
    
    return {
        "news":title
    }

# # ============================================================================================
# url = "https://www.geo.tv/"
# response = requests.get(url)


# soup = BeautifulSoup(response.text , "html.parser")

# title = []

# for item in soup.find_all("a",class_="open-section"):
#     title.append(item.text)
    

# # print(title)