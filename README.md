# FastAPI Backend Project

Backend-приложение на FastAPI с PostgreSQL, Alembic и тестами.

---

# Установка зависимостей

## 1. Создать виртуальное окружение

bash python3 -m venv venv 

## 2. Активировать виртуальное окружение

bash source venv/bin/activate 

## 3. Установить зависимости

bash pip install -r requirements.txt 

## 4. Установить psycopg2 для Alembic

bash pip install psycopg2-binary 

---

# Запуск PostgreSQL

## Запустить Docker Desktop

После запуска Docker выполнить:

bash docker compose up -d 

Проверить контейнеры:

bash docker compose ps 

---

# Настройка .env

Создать файл .env на основе .env.example:

bash cp .env.example .env 

---

# Применение миграций

bash alembic upgrade head 

---

# Запуск приложения

bash python run.py 

или

bash uvicorn app.main:app --reload 

---

# Проверка основной функциональности

## Swagger документация

После запуска приложение будет доступно:

text http://localhost:8000/docs 

---

# Проверка API

## Проверка работы сервера

bash curl -X GET http://localhost:8000/health 

---

## Создание продукта

bash curl -X POST http://localhost:8000/api/v1/products/ \ -H "Content-Type: application/json" \ -d '{   "title": "MacBook Pro",   "price": 2499.99,   "count": 10,   "description": "Apple laptop" }' 

---

## Получение списка продуктов

bash curl -X GET http://localhost:8000/api/v1/products/ 

---

## Регистрация пользователя

bash curl -X POST http://localhost:8000/api/v1/users/register \ -H "Content-Type: application/json" \ -d '{   "username": "john_doe",   "age": 25,   "email": "john@example.com",   "password": "Secure123" }' 

---

# Тестирование ключевых сценариев

## Запуск всех тестов

bash pytest -v 

---

## Тесты продуктов

bash pytest tests/test_products.py -v 

---

## Тесты пользователей

bash pytest tests/test_users.py -v 

---

## Тесты валидации

bash pytest tests/test_validation.py -v 

---

# Структура проекта

text fastapi-project/ ├── app/ ├── alembic/ ├── tests/ ├── docker-compose.yml ├── requirements.txt ├── README.md ├── pytest.ini ├── run.py └── .env.example 
