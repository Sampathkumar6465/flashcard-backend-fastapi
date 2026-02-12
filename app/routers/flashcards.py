from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import crud, schemas, database

router = APIRouter()

@router.post("/", response_model=schemas.Flashcard)
def create_flashcard(flashcard: schemas.FlashcardCreate, owner_id: int, db: Session = Depends(database.get_db)):
    return crud.create_flashcard(db, flashcard, owner_id)

@router.get("/", response_model=list[schemas.Flashcard])
def read_flashcards(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    return crud.get_flashcards(db, skip, limit)
