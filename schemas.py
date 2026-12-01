from pydantic import BaseModel, ConfigDict

print("[schemas.py] файл выполняется")

class Idea(BaseModel):
    title: str

class IdeaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str

class GoalCreate(BaseModel):
    title: str
    description : str | None = None

class GoalUpdate(BaseModel):
    title: str
    description : str | None = None
    is_done : bool

class GoalOut(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    id: int
    title: str
    description : str | None = None
    is_done : bool