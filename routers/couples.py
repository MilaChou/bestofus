from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_session
from models import CoupleDB
from schemas import CoupleCreate, CoupleOut, GoalOut, IdeaOut

router = APIRouter(prefix="/couples", tags=["couples"])

@router.post("", response_model=CoupleOut, status_code=201)
def create_couple(couple : CoupleCreate, session : Session = Depends(get_session)):
    new = CoupleDB(title = couple.title)
    session.add(new)
    session.commit()
    return new

@router.get("/{couple_id}", response_model=CoupleOut)
def get_couple(couple_id : int, session : Session = Depends(get_session)):
    couple = session.get(CoupleDB, couple_id)
    if couple is None:
        raise HTTPException(404, detail= "Пара не найдена")
    return couple

@router.get("/{couple_id}/ideas", response_model=list[IdeaOut])
def couple_ideas(couple_id : int,  session : Session = Depends(get_session)):
    couple = session.get(CoupleDB, couple_id)
    if couple is None:
        raise HTTPException(status_code = 404, detail = 'Пара не найдена')
    return couple.ideas


@router.get("/{couple_id}/goals", response_model=list[GoalOut])
def couple_goals(couple_id : int,  session : Session = Depends(get_session)):
    couple = session.get(CoupleDB, couple_id)
    if couple is None:
        raise HTTPException(status_code = 404, detail = 'Пара не найдена')
    return couple.goals


