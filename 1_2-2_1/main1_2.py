from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from models import User, Feedback
from typing import List

my_user = User(name="Лариса Джем", id=1)
feedback_storage: List[Feedback] = []

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("index.html", "r", encoding="utf-8") as f:
        html_file = f.read()

    return HTMLResponse(content=html_file)

@app.get("/users")
async def get_user():
    return my_user


@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedback_storage.append(feedback)
    return JSONResponse(
        content={"message": f"Feedback received. Thank you, {feedback.name}."},
        status_code=201
    )
