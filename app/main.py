from fastapi import FastAPI
from app.routers import questions, answers

app = FastAPI(title="Q&A Service", description="Q&A Service", version="0.1.0")

app.include_router(answers.router)
app.include_router(questions.router)

@app.get("/")
def func():
    return {"message": "Сервис запущен!"}


