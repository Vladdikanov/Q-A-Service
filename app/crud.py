from sqlalchemy.orm import Session
from app import schemas
from sqlalchemy import desc
from app.models import Question, Answer
from app.utils.logger import get_logger, log_execution

logger = get_logger("crud")

@log_execution(logger)
def create_question(db: Session, question: schemas.QuestionCreate):
    db_question = Question(text=question.text)
    print(db_question)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    logger.info(f"Создан новый вопрос ID: {db_question.id}")
    return db_question
@log_execution(logger)
def get_questions(db: Session, skip: int = 0, limit: int = 100):
    questions = db.query(Question).order_by(desc(Question.created_at)).offset(skip).limit(limit).all()
    logger.debug(f"Получено {len(questions)} вопросов")
    return questions
@log_execution(logger)
def get_question(db: Session, question_id: int):
    question = db.query(Question).filter(Question.id == question_id).first()
    if question:
        logger.debug(f"Получен вопрос ID: {question_id}")
    else:
        logger.warning(f"Вопрос не найден ID: {question_id}")
    return question
@log_execution(logger)
def delete_question(db: Session, question_id: int):
    db_question = db.query(Question).filter(Question.id == question_id).first()
    if db_question:
        db.delete(db_question)
        db.commit()
        logger.info(f"Удален вопрос ID: {question_id}")
    else:
        logger.warning(f"Вопрос для удаления не найден ID: {question_id}")
    return db_question
@log_execution(logger)
def create_answer(db: Session, answer: schemas.AnswerCreate, question_id: int):
    db_answer = Answer(
        text=answer.text,
        user_id=answer.user_id,
        question_id=question_id
    )
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    logger.info(f"Создан ответ ID: {db_answer.id} на вопрос ID: {question_id}")
    return db_answer
@log_execution(logger)
def get_answers_for_question(db: Session, question_id: int):
    answers = db.query(Answer).filter(Answer.question_id == question_id).all()
    logger.debug(f"Получено {len(answers)} ответов на вопрос ID: {question_id}")
    return answers
@log_execution(logger)
def get_answer(db: Session, answer_id: int):
    answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if answer:
        logger.debug(f"Получен ответ ID: {answer_id}")
    else:
        logger.warning(f"Ответ не найден ID: {answer_id}")
    return answer
@log_execution(logger)
def delete_answer(db: Session, answer_id: int):
    db_answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if db_answer:
        db.delete(db_answer)
        db.commit()
        logger.info(f"Ответ удален ID: {answer_id}")
    else:
        logger.warning(f"Ответ для удаления не был найден ID: {answer_id}")
    return db_answer