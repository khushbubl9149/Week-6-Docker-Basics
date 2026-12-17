
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello! My first Docker project."
    }

@app.get("/about")
def about():
    return {
        "project": "Docker Basics",
        "week": 6,
        "status": "Learning Docker"
    }
