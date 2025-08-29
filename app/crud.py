from sqlalchemy.orm import Session
from app import schemas
from sqlalchemy import desc
from app.models import Question, Answer


def create_question(db: Session, question: schemas.QuestionCreate):
    db_question = Question(text=question.text)
    print(db_question)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question

def get_questions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Question).order_by(desc(Question.created_at)).offset(skip).limit(limit).all()

def get_question(db: Session, question_id: int):
    return db.query(Question).filter(Question.id == question_id).first()

def delete_question(db: Session, question_id: int):
    db_question = db.query(Question).filter(Question.id == question_id).first()
    if db_question:
        db.delete(db_question)
        db.commit()
    return db_question

def create_answer(db: Session, answer: schemas.AnswerCreate, question_id: int):
    db_answer = Answer(
        text=answer.text,
        user_id=answer.user_id,
        question_id=question_id
    )
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer

def get_answers_for_question(db: Session, question_id: int):
    return db.query(Answer).filter(Answer.question_id == question_id).all()

def get_answer(db: Session, answer_id: int):
    return db.query(Answer).filter(Answer.id == answer_id).first()

def delete_answer(db: Session, answer_id: int):
    db_answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if db_answer:
        db.delete(db_answer)
        db.commit()
    return db_answer