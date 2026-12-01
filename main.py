from fastapi import FastAPI 
from database import engine, Base 
import models  # не удалять: регистрирует таблицы в Base.metadata до create_all

from routers import ideas
from routers import goals


print("[main.py] Base знает таблицы:", list(Base.metadata.tables.keys()))
Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(ideas.router)
app.include_router(goals.router)

