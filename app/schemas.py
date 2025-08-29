from pydantic import BaseModel
from typing import List
from datetime import datetime

class QuestionBase(BaseModel):
    text: str


class Question(QuestionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
class QuestionCreate(QuestionBase):
    pass



class AnswerBase(BaseModel):
    text: str
    user_id: str

class AnswerCreate(AnswerBase):
    pass


class Answer(AnswerBase):
    id: int
    question_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class QuestionWithAnswers(Question):
    answers: List['Answer'] = []

