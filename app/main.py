from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.routers import questions, answers
from app.logging_config import setup_logging
from app.middleware.logging_middleware import LoggingMiddleware
from app.db import engine, Base

logger = setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Запуск приложения")

    # Base.metadata.create_all(bind=engine)
    # logger.info("Созданные таблицы базы данных")

    yield

    logger.info("Завершение работы приложения")

app = FastAPI(title="Q&A Service", description="Q&A Service", version="0.1.0", lifespan=lifespan)

app.add_middleware(LoggingMiddleware)
app.include_router(answers.router)
app.include_router(questions.router)

@app.get("/")
def read_root():
    logger.info("Доступ к корню API ")
    return {"message": "Q&A Service готов к работе"}

@app.get("/health")
def health_check():
    logger.debug("Проверка работоспособности")
    return {"status": "Работает"}



