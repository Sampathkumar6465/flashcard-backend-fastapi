from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True)  # ✅ add length

    flashcards = relationship("Flashcard", back_populates="owner")
    progress = relationship("Progress", back_populates="student")

class Flashcard(Base):
    __tablename__ = "flashcards"
    id = Column(Integer, primary_key=True, index=True)
    question = Column(String(255), index=True)  # ✅ add length
    answer = Column(String(255))                # ✅ add length
    subject = Column(String(50))                # ✅ add length
    owner_id = Column(Integer, ForeignKey("students.id"))

    owner = relationship("Student", back_populates="flashcards")

class Progress(Base):
    __tablename__ = "progress"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    flashcard_id = Column(Integer, ForeignKey("flashcards.id"))
    status = Column(String(50), default="not_started")  # ✅ add length

    student = relationship("Student", back_populates="progress")
