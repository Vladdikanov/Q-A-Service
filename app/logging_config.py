import sys
import logging
from pythonjsonlogger import jsonlogger
from logging.handlers import RotatingFileHandler
import os


def setup_logging():

    logger = logging.getLogger("qa_api")
    logger.setLevel(logging.INFO)

    json_formatter = jsonlogger.JsonFormatter(
        '%(asctime)s %(levelname)s %(name)s %(message)s %(module)s %(funcName)s',
        json_ensure_ascii=False
    )

    console_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(console_formatter)

    os.makedirs("logs", exist_ok=True)
    file_handler = RotatingFileHandler(
        "logs/app.log",
        maxBytes=10485760,  # 10MB
        backupCount=5
    )
    file_handler.setFormatter(json_formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.INFO)

    return logger


# Глобальный логгер
logger = setup_logging()