
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

print("[database.py] файл выполняется")

engine = create_engine("sqlite:///ideas.db", echo=True)

class Base(DeclarativeBase):
    pass


def get_session():
    print("[dep] открываю сессию")
    with Session(engine) as session:
        yield session
    print("[dep] сессия закрыта")