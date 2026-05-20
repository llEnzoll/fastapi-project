# FastAPI Backend Project

Production-ready FastAPI backend с PostgreSQL, Alembic, Docker и полным тестовым покрытием.

## 📋 Содержание

- [Требования](#требования)
- [Установка Python (macOS)](#установка-python-macos)
- [Настройка проекта](#настройка-проекта)
- [Запуск PostgreSQL через Docker](#запуск-postgresql-через-docker)
- [Alembic миграции](#alembic-миграции)
- [Запуск приложения](#запуск-приложения)
- [Swagger документация](#swagger-документация)
- [Запуск тестов](#запуск-тестов)
- [Примеры запросов](#примеры-запросов)
- [Структура проекта](#структура-проекта)
- [Загрузка на GitHub](#загрузка-на-github)
- [Решение проблем](#решение-проблем-macos)

## Требования

- Python 3.12+
- Docker и Docker Compose
- pip (менеджер пакетов Python)
- Git

## Установка Python (macOS)

### Способ 1: Через Homebrew (рекомендуется)

```bash
# Установка Homebrew (если не установлен)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Установка Python 3.12
brew install python@3.12

# Проверка версии
python3.12 --version