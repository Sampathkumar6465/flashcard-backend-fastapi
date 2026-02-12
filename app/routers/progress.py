from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import crud, schemas, database

router = APIRouter()

@router.post("/", response_model=schemas.Progress)
def create_progress(progress: schemas.ProgressCreate, db: Session = Depends(database.get_db)):
    return crud.create_progress(db, progress)

@router.get("/{student_id}", response_model=list[schemas.Progress])
def get_progress(student_id: int, db: Session = Depends(database.get_db)):
    return crud.get_progress_by_student(db, student_id)
