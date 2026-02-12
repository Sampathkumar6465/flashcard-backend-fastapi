from pydantic import BaseModel

# Flashcards
class FlashcardBase(BaseModel):
    question: str
    answer: str
    subject: str

class FlashcardCreate(FlashcardBase):
    pass

class Flashcard(FlashcardBase):
    id: int
    owner_id: int
    class Config:
        orm_mode = True

# Students
class StudentBase(BaseModel):
    name: str

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    class Config:
        orm_mode = True

# Progress
class ProgressBase(BaseModel):
    flashcard_id: int
    status: str

class ProgressCreate(ProgressBase):
    student_id: int

class Progress(ProgressBase):
    id: int
    student_id: int
    class Config:
        orm_mode = True
