# FastAPI Backend Project

Production-ready FastAPI backend с PostgreSQL, Alembic, Docker и полным тестовым покрытием.

---

# 📋 Содержание

- Требования
- Установка Python (macOS)
- Настройка проекта
- Запуск PostgreSQL через Docker
- Alembic миграции
- Запуск приложения
- Swagger документация
- API Endpoints
- Запуск тестов
- Примеры запросов
- Структура проекта
- Загрузка на GitHub
- Решение проблем (macOS)

---

# Требования

- Python 3.12+
- Docker Desktop
- Docker Compose
- Git

---

# Установка Python (macOS)

## Способ 1: Через Homebrew (рекомендуется)

bash # Установка Homebrew /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"  # Установка Python 3.12 brew install python@3.12  # Проверка версии python3.12 --version 

## Способ 2: Через официальный сайт

Скачать Python:

https://www.python.org/downloads/

---

# Настройка проекта

## 1. Перейти в папку проекта

bash cd fastapi-project 

---

## 2. Создать виртуальное окружение

bash python3.12 -m venv venv 

---

## 3. Активировать виртуальное окружение

bash source venv/bin/activate 

---

## 4. Обновить pip

bash pip install --upgrade pip 

---

## 5. Установить зависимости

bash pip install -r requirements.txt 

---

## 6. Установить psycopg2 для Alembic

bash pip install psycopg2-binary 

---

# Настройка .env файла

## Скопировать .env.example

bash cp .env.example .env 

---

## Содержимое .env

env POSTGRES_USER=postgres POSTGRES_PASSWORD=postgres POSTGRES_DB=fastapi_db POSTGRES_HOST=localhost POSTGRES_PORT=5433  DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5433/fastapi_db  APP_HOST=0.0.0.0 APP_PORT=8000  DEBUG=True 

---

# Запуск PostgreSQL через Docker

## Установка Docker Desktop

bash brew install --cask docker 

После установки открой Docker Desktop.

---

## Запуск PostgreSQL

bash docker compose up -d 

---

## Проверка контейнеров

bash docker compose ps 

---

## Просмотр логов PostgreSQL

bash docker compose logs postgres 

---

## Остановка контейнеров

bash docker compose down 

---

## Полное удаление контейнеров и volume

bash docker compose down -v 

---

# Подключение к PostgreSQL

bash docker compose exec postgres psql -U postgres -d fastapi_db 

---

## Полезные команды PostgreSQL

sql \dt 

Показать таблицы

sql \d products 

Структура таблицы products

sql SELECT * FROM products; 

Показать все записи

sql \q 

Выход

---

# Alembic миграции

## Проверить текущую миграцию

bash alembic current 

---

## История миграций

bash alembic history 

---

## Применить все миграции

bash alembic upgrade head 

---

## Откатить последнюю миграцию

bash alembic downgrade -1 

---

## Откат до определенной версии

bash alembic downgrade 001 

---

# Создание новой миграции

bash alembic revision --autogenerate -m "add new field" 

---

# Применение новой миграции

bash alembic upgrade head 

---

# Добавление тестовых данных

bash docker compose exec postgres psql -U postgres -d fastapi_db 

---

## SQL запрос

sql INSERT INTO products (title, price, count, description) VALUES ('MacBook Pro 16"', 2499.99, 10, 'Apple laptop'), ('iPhone 15 Pro', 999.99, 25, 'Apple smartphone'); 

---

## Проверка данных

sql SELECT * FROM products; 

---

# Запуск приложения

## Активация venv

bash source venv/bin/activate 

---

## Запуск через run.py

bash python run.py 

---

## Или через uvicorn

bash uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 

---

# Swagger документация

Swagger UI:

text http://localhost:8000/docs 

---

ReDoc:

text http://localhost:8000/redoc 

---

OpenAPI JSON:

text http://localhost:8000/openapi.json 

---

# API Endpoints

# Health Check

| Метод | URL | Описание |
|---|---|---|
| GET | /health | Проверка API |
| GET | / | Информация об API |

---

# Products

| Метод | URL | Описание |
|---|---|---|
| POST | /api/v1/products/ | Создать продукт |
| GET | /api/v1/products/ | Получить все продукты |
| GET | /api/v1/products/{id} | Получить продукт |
| PUT | /api/v1/products/{id} | Обновить продукт |
| DELETE | /api/v1/products/{id} | Удалить продукт |

---

# Users

| Метод | URL | Описание |
|---|---|---|
| POST | /api/v1/users/register | Регистрация |
| GET | /api/v1/users/{id} | Получить пользователя |
| DELETE | /api/v1/users/{id} | Удалить пользователя |

---

# Exceptions

| Метод | URL | Код |
|---|---|---|
| GET | /api/v1/users/exception/a | 418 |
| GET | /api/v1/users/exception/b | 451 |

---

# Запуск тестов

## Установка тестовых зависимостей

bash pip install pytest pytest-asyncio httpx faker aiosqlite pytest-cov 

---

## Запуск всех тестов

bash pytest -v 

---

## Запуск конкретного файла

bash pytest tests/test_products.py -v 

bash pytest tests/test_users.py -v 

bash pytest tests/test_validation.py -v 

---

## Запуск конкретного теста

bash pytest tests/test_users.py::TestUserEndpoints::test_create_user_success -v 

---

## Покрытие кода

bash pytest --cov=app --cov-report=term-missing -v 

---

## HTML отчет

bash pytest --cov=app --cov-report=html -v 

---

## Открыть HTML отчет

bash open htmlcov/index.html 

---

# Примеры запросов

# Health Check

bash curl -X GET http://localhost:8000/health 

---

# Создание продукта

bash curl -X POST http://localhost:8000/api/v1/products/ \ -H "Content-Type: application/json" \ -d '{ "title": "MacBook Pro 16", "price": 2499.99, "count": 10, "description": "Apple laptop" }' 

---

# Получение всех продуктов

bash curl -X GET http://localhost:8000/api/v1/products/ 

---

# Получение продукта

bash curl -X GET http://localhost:8000/api/v1/products/1 

---

# Обновление продукта

bash curl -X PUT http://localhost:8000/api/v1/products/1 \ -H "Content-Type: application/json" \ -d '{ "title": "Updated Product", "price": 2999.99 }' 

---

# Удаление продукта

bash curl -X DELETE http://localhost:8000/api/v1/products/1 

---

# Регистрация пользователя

bash curl -X POST http://localhost:8000/api/v1/users/register \ -H "Content-Type: application/json" \ -d '{ "username": "john_doe", "age": 25, "email": "john@example.com", "password": "Secure123", "phone": "+123456789" }' 

---

# Validation Error

bash curl -X POST http://localhost:8000/api/v1/users/register \ -H "Content-Type: application/json" \ -d '{ "username": "test", "age": 15, "email": "wrong-email", "password": "123" }' 

---

# CustomExceptionA

bash curl -X GET http://localhost:8000/api/v1/users/exception/a 

---

# CustomExceptionB

bash curl -X GET http://localhost:8000/api/v1/users/exception/b 

---

# Структура проекта

text fastapi-project/ ├── app/ ├── alembic/ ├── tests/ ├── docker-compose.yml ├── requirements.txt ├── README.md ├── pytest.ini ├── run.py ├── alembic.ini ├── .env.example └── .gitignore 

---

# Загрузка на GitHub

## Инициализация Git

bash git init 

---

## Добавить файлы

bash git add . 

---

## Создать commit

bash git commit -m "Initial commit" 

---

## Добавить GitHub репозиторий

bash git remote add origin https://github.com/YOUR_USERNAME/fastapi-project.git 

---

## Отправить проект

bash git branch -M main 

bash git push -u origin main 

---

# Решение проблем (macOS)

# Порт 5432 занят

bash lsof -i :5432 

Изменить порт в .env:

env POSTGRES_PORT=5433 

---

# Ошибка psycopg2

bash pip install psycopg2-binary 

---

# Docker не запускается

bash killall Docker 

bash open -a Docker 

---

# Полный сброс venv

bash deactivate 

bash rm -rf venv 

bash python3.12 -m venv venv 

bash source venv/bin/activate 

bash pip install -r requirements.txt 

---

# Быстрый старт

bash cd fastapi-project  python3.12 -m venv venv  source venv/bin/activate  pip install --upgrade pip  pip install -r requirements.txt  pip install psycopg2-binary  cp .env.example .env  docker compose up -d  alembic upgrade head  python run.py 

---

# Открыть Swagger

bash open http://localhost:8000/docs 

---

# Технологии

- FastAPI
- PostgreSQL
- SQLAlchemy 2.0
- Alembic
- Docker Compose
- pytest
- httpx
- Faker
- Pydantic v2
- asyncpg
