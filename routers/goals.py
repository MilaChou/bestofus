from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_session
from models import GoalDB
from schemas import GoalCreate, GoalOut, GoalUpdate

router = APIRouter(prefix="/goals", tags = ["goals"])

@router.post("", response_model=GoalOut, status_code=201)
def create_goal(goal : GoalCreate, session : Session = Depends(get_session)):
    new = GoalDB(title = goal.title, description = goal.description)
    session.add(new)
    session.commit()
    return new

@router.get("", response_model=list[GoalOut])
def list_goals(session : Session = Depends(get_session)):
    rows = session.scalars(select(GoalDB)).all()
    return rows

@router.get('/active', response_model = list[GoalOut])
def active_goals(session : Session = Depends(get_session)):
    rows =  session.scalars(select(GoalDB).where(GoalDB.is_done == True)).all()
    return rows

@router.get('/{goal_id}', response_model=GoalOut)
def get_goal(goal_id : int, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id )
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    return goal

@router.patch("/{goal_id}", response_model=GoalOut)
def patch_goal(goal_id: int, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id)
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    goal.is_done = True
    session.commit()
    return goal

@router.put('/{goal_id}', response_model=GoalOut)
def update_goal( goal_id : int, new_goal : GoalUpdate, session : Session = Depends(get_session)):
    goal = session.get(GoalDB, goal_id)
    if goal is None:
        raise HTTPException(404, detail= "такого айди нет")
    goal.title = new_goal.title
    goal.description = new_goal.description
    goal.is_done = new_goal.is_done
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



