"""
SQLAlchemy model for Question Bank
"""

from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum
from datetime import datetime


class DifficultyLevel(str, enum.Enum):
    """Enum for difficulty levels"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Question(Base):
    """
    Question model for storing questions in the database
    
    Attributes:
        id: Unique identifier
        subject: Subject name
        question_text: The actual question
        marks: Marks for the question (2 or 10)
        unit: Unit/Chapter the question belongs to
        difficulty: Difficulty level (easy, medium, hard)
        or_group: Group ID for OR questions (questions with same or_group are alternatives)
        last_used: Date when this question was last used in a paper
        created_at: Timestamp when record was created
    """
    
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String(255), nullable=False, index=True)
    question_text = Column(String(5000), nullable=False)
    marks = Column(Integer, nullable=False, index=True)  # 2 or 10
    unit = Column(String(255), nullable=False, index=True)
    difficulty = Column(Enum(DifficultyLevel), nullable=False, index=True)
    or_group = Column(String(255), nullable=True, index=True)  # Group ID for OR questions
    last_used = Column(DateTime, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Question(id={self.id}, subject={self.subject}, marks={self.marks}, unit={self.unit})>"
