from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

print("[models.py] файл выполняется")

class IdeaDB(Base):
    __tablename__ = "ideas"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))

class GoalDB(Base):
    __tablename__ = "goals"
    id : Mapped[int] = mapped_column(primary_key = True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(String(1000), default = None)
    is_done: Mapped[bool] = mapped_column(default = False)