#  Q&A Service - сервис вопросов и ответов
### ⚙️ Стек технологий
> Python 3.10  
> FastAPI  
> PostgreSQL  
> SQLAlchemy  
> Docker & Docker Compose  
> Adminer  

### 🚀 Установка и запуск

```sh/
# Сборка и запуск контейнеров
docker-compose up --build

# Применение миграций
docker exec app_qa alembic upgrade head
```
##### FastAPI документация по API будет доступена:
👉 http://localhost:8000/docs

##### Adminer будет доступен:
👉 http://localhost:8080

##### Логин для Adminer:
System: PostgreSQL  
Server: db  
Username: postgres  
Password: postgres  
Database: postgres  