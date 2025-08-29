from fastapi import APIRouter, status, Depends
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



