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

@router.get("/answers/{answer_id}", response_model=schemas.Answer)
def read_answer(answer_id: int, db: Session = Depends(get_db)):
    db_answer = crud.get_answer(db, answer_id=answer_id)
    if db_answer is None:
        raise HTTPException(status_code=404, detail="Ответ не найден")
    return db_answer

@router.delete("/answers/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_answer(answer_id: int, db: Session = Depends(get_db)):
    db_answer = crud.delete_answer(db, answer_id=answer_id)
    if db_answer is None:
        raise HTTPException(status_code=404, detail="Ответ не найден")
    return None