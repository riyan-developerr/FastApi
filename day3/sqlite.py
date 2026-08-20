import sqlite3
from fastapi import FastAPI

app = FastAPI()

conn = sqlite3.connect("test.db",check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
      CREATE TABLE IF NOT EXISTS customers(
          id INT PRIMARY KEY,
          title TEXT,
          status TEXT    
        ) 
""")

conn.commit()

@app.get("/")
def connection():
    return {
        "message":"Sqlite connected successfully"
    }