from fastapi import FastAPI
from app.routers import flashcards, students, progress
from app.database import Base, engine

#  Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include routers
app.include_router(flashcards.router, prefix="/flashcards", tags=["Flashcards"])
app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(progress.router, prefix="/progress", tags=["Progress"])
