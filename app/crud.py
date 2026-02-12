from sqlalchemy.orm import Session
from . import models, schemas

# Flashcards
def create_flashcard(db: Session, flashcard: schemas.FlashcardCreate, owner_id: int):
    db_flashcard = models.Flashcard(**flashcard.dict(), owner_id=owner_id)
    db.add(db_flashcard)
    db.commit()
    db.refresh(db_flashcard)
    return db_flashcard

def get_flashcards(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Flashcard).offset(skip).limit(limit).all()

# Students
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

# Progress
def create_progress(db: Session, progress: schemas.ProgressCreate):
    db_progress = models.Progress(**progress.dict())
    db.add(db_progress)
    db.commit()
    db.refresh(db_progress)
    return db_progress

def get_progress_by_student(db: Session, student_id: int):
    return db.query(models.Progress).filter(models.Progress.student_id == student_id).all()
