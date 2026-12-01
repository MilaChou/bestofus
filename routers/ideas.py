from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import get_session
from models import IdeaDB, CoupleDB
from schemas import IdeaCreate, IdeaOut, IdeaUpdate


router = APIRouter(prefix = "/ideas", tags = ["ideas"])

@router.get("", response_model=list[IdeaOut])
def list_ideas(session: Session = Depends(get_session)):
    rows = session.scalars(select(IdeaDB)).all()
    return rows


@router.post("", status_code= 201, response_model = IdeaOut)
def create_idea(idea : IdeaCreate, session : Session = Depends(get_session)):
    couple = session.get(CoupleDB, idea.couple_id)
    if couple is None:
        raise HTTPException(404, detail= "Такой пары пока  нет")
    new = IdeaDB(title = idea.title,  couple_id = idea.couple_id)
    session.add(new)
    session.commit()
    return  new

@router.get("/count")
def count_ideas(session: Session = Depends(get_session)):
    rows = session.scalars(select(IdeaDB)).all()
    return {"count": len(rows)}

@router.get("/{idea_id}",  response_model = IdeaOut)
def get_idea(idea_id : int, session : Session = Depends(get_session)):
    idea = session.get(IdeaDB, idea_id)
    if idea is None:
        raise HTTPException(404, detail= "такого айди нет")
    return  idea

@router.delete("/{idea_id}", response_model=IdeaOut)
def delete_idea(idea_id: int, session : Session = Depends(get_session)):
    idea_del = session.get(IdeaDB, idea_id)
    if idea_del is None:
        raise HTTPException(status_code=404, detail = "Удаление невозможно, такой идеи нет")
    session.delete(idea_del)
    session.commit()
    return idea_del

@router.put("/{idea_id}", response_model = IdeaOut)
def update_idea(idea_id : int, new_idea : IdeaUpdate, session : Session = Depends(get_session)): 
    idea = session.get(IdeaDB, idea_id)
    if idea is None:
        raise HTTPException(status_code = 404, detail = 'Такого айди нет, изменить нельзя')
    idea.title  = new_idea.title
    session.commit()
    return idea
