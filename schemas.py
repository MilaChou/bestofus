from pydantic import BaseModel, ConfigDict, Field


class IdeaCreate(BaseModel):
    title: str = Field(min_length = 1, max_length = 200)
    couple_id : int

class IdeaUpdate(BaseModel):
    title: str = Field(min_length = 1, max_length = 200)

class IdeaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str 
    couple_id : int


class GoalCreate(BaseModel):
    title: str = Field(min_length = 1, max_length = 200)
    description : str | None = Field(None, max_length = 1000)
    couple_id : int

class GoalUpdate(BaseModel):
    title: str  = Field(min_length = 1, max_length = 200)
    description : str | None = Field(None, max_length = 1000)
    is_done : bool

class GoalOut(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    id: int
    title: str
    description : str | None = None
    is_done : bool
    couple_id : int

class GoalPatch(BaseModel):
    title: str | None  = Field(None, min_length = 1, max_length = 200)
    description: str | None = Field(None, max_length = 1000)
    is_done: bool | None = None

class CoupleCreate(BaseModel):
    title: str = Field(min_length=1, max_length = 100)

class CoupleOut(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    id: int
    title: str 



