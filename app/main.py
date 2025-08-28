from fastapi import FastAPI

app = FastAPI(title="Q&A Service", description="Q&A Service", version="0.1.0")

@app.get("/")
def func():
    return {"message": "Сервис запущен!"}

