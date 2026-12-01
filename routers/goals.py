from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_session
from models import GoalDB, CoupleDB
from schemas import GoalOut, GoalCreate, GoalUpdate, GoalPatch

router = APIRouter(prefix="/goals", tags = ["goals"])

@router.post("", response_model=GoalOut, status_code=201)
def create_goal(goal : GoalCreate, session : Session = Depends(get_session)):
    couple = session.get(CoupleDB, goal.couple_id)
    if couple is None:
        raise HTTPException(404, detail= "Такой пары пока  нет")
    new = GoalDB(title = goal.title, description = goal.description, couple_id = goal.couple_id)
    session.add(new)
    session.commit()
    return new

@router.get("", response_model=list[GoalOut])
def list_goals(is_done: bool | None = None, session : Session = Depends(get_session)):
    stmt = select(GoalDB)
    if is_done is not None:
        stmt = stmt.where(GoalDB.is_done == is_done)
    rows = session.scalars(stmt).all()
    return rows

@router.get('/{goal_id}', response_model=GoalOut)
def get_goal(goal_id : int, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id )
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    return goal

@router.patch("/{goal_id}", response_model=GoalOut)
def patch_goal(goal_new : GoalPatch, goal_id: int, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id)
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    data = goal_new.model_dump(exclude_unset = True)
    for field, value in data.items():
        setattr(goal,field, value)
    session.commit()
    return goal

@router.put('/{goal_id}', response_model=GoalOut)
def update_goal( goal_id : int, new_goal : GoalUpdate, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id)
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    data = new_goal.model_dump()
    for field, value in data.items():
        setattr(goal,field, value )
    session.commit()
    return goal

@router.delete("/{goal_id}", response_model=GoalOut)
def delete_goal(goal_id : int, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id)
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    session.delete(goal)
    session.commit()
    return goal



