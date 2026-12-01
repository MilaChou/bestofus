# BESTOFUS

Бэкенд приложения для пар: общее пространство, где двое хранят идеи и цели.

## Стек

Python, FastAPI, SQLAlchemy 2.0, SQLite, Pydantic

## Что реализовано

- REST API для идей и целей: полный CRUD
- Разделение на модели БД (SQLAlchemy) и схемы (Pydantic)
- Роутеры для каждого ресурса
- Правильные коды ответов: 201 при создании, 404 для несуществующих записей
- Пары и связь «один ко многим» с идеями и целями
- Фильтр целей по is_done
-  Валидацию через Field, частичное обновление через PATCH, тесты на pytest с отдельной тестовой базой;

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
pytest -v #запуск тестов
```

Документация API: http://127.0.0.1:8000/docs

## В планах

- Docker
- PostgreSQL