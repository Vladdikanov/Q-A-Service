from fastapi import APIRouter, status, Depends, HTTPException
from app.db import get_db
from sqlalchemy.orm import Session
from app import crud
from app import schemas
from typing import List


router = APIRouter(tags=["answers"])

@router.post("/questions/{question_id}/answers/", response_model=schemas.Answer, status_code=status.HTTP_201_CREATED)
def create_answer(question_id: int, answer: schemas.AnswerCreate, db: Session = Depends(get_db)):
    answer_db = crud.get_question(db, question_id=question_id)
    if answer_db is None:
        raise HTTPException(status_code=404, detail="Вопрос не найден")
    return crud.create_answer(db=db, answer=answer, question_id=question_id)
