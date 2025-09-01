import logging
from functools import wraps
from typing import Callable, Any


def get_logger(name: str = "qa_api") -> logging.Logger:
    return logging.getLogger(name)


def log_execution(logger: logging.Logger = None):

    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            func_logger = logger or get_logger(f"{func.__module__}.{func.__name__}")

            try:
                func_logger.info(
                    "Начато выполнение функции",
                    extra={"function": func.__name__, "args": args, "kwargs": kwargs}
                )

                result = func(*args, **kwargs)

                func_logger.info(
                    "Выполнение функции завершено",
                    extra={"function": func.__name__, "result_type": type(result).__name__}
                )

                return result

            except Exception as e:
                func_logger.error(
                    "Не удалось выполнить функцию",
                    extra={
                        "function": func.__name__,
                        "error": str(e),
                        "exception_type": type(e).__name__
                    },
                    exc_info=True
                )
                raise

        return wrapper

    return decorator