from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

class CoupleDB(Base):
    __tablename__ =  "couples"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))

    ideas: Mapped[list["IdeaDB"]] = relationship(back_populates = "couple")
    goals: Mapped[list["GoalDB"]] = relationship(back_populates = "couple")

class IdeaDB(Base):
    __tablename__ = "ideas"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    couple_id: Mapped[int] = mapped_column(ForeignKey("couples.id"), index=True)

    couple: Mapped["CoupleDB"] = relationship(back_populates = "ideas")



class GoalDB(Base):
    __tablename__ = "goals"
    id : Mapped[int] = mapped_column(primary_key = True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(String(1000), default = None)
    is_done: Mapped[bool] = mapped_column(default = False)
    couple_id: Mapped[int] = mapped_column(ForeignKey("couples.id"), index=True)

    couple: Mapped["CoupleDB"] = relationship(back_populates = "goals")
