from fastapi import APIRouter, status, Depends, HTTPException
from app.db import get_db
from sqlalchemy.orm import Session
from app import crud
from app import schemas
from typing import List


router = APIRouter(prefix="/questions", tags=["questions"])

@router.post("/", response_model=schemas.Question, status_code=status.HTTP_201_CREATED)
def create_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    return crud.create_question(db=db, question=question)

@router.get("/", response_model=List[schemas.Question], status_code=status.HTTP_200_OK)
def get_questions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_questions(db, skip=skip, limit=limit)

@router.get("/{question_id}", response_model=schemas.QuestionWithAnswers, status_code=status.HTTP_200_OK)
def read_question(question_id: int, db: Session = Depends(get_db)):
    db_question = crud.get_question(db=db, question_id=question_id)
    if db_question is None:
        raise HTTPException("404", 'Вопрос не найден')
    answers = crud.get_answers_for_question(db=db, question_id=question_id)
    data_answers = schemas.QuestionWithAnswers.from_orm(db_question)
    data_answers.answers = answers
    return data_answers

@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(question_id: int, db: Session = Depends(get_db)):
    db_question = crud.delete_question(db, question_id=question_id)
    if db_question is None:
        raise HTTPException(status_code=404, detail='Вопрос не найден')
    return None



