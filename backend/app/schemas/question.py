"""
Pydantic schemas for request/response validation
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class DifficultyLevel(str, Enum):
    """Enum for difficulty levels in schema"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class QuestionCreate(BaseModel):
    """
    Schema for creating a new question
    """
    subject: str = Field(..., min_length=1, max_length=255, description="Subject name")
    question_text: str = Field(..., min_length=1, max_length=5000, description="The question")
    marks: int = Field(..., ge=2, le=10, description="Marks (2 or 10)")
    unit: str = Field(..., min_length=1, max_length=255, description="Unit/Chapter")
    difficulty: DifficultyLevel = Field(..., description="Difficulty level")
    or_group: Optional[str] = Field(None, max_length=255, description="OR group ID for alternative questions")


class QuestionResponse(BaseModel):
    """
    Schema for question response
    """
    id: int
    subject: str
    question_text: str
    marks: int
    unit: str
    difficulty: DifficultyLevel
    or_group: Optional[str]
    last_used: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True


class BulkUploadRequest(BaseModel):
    """
    Schema for bulk uploading questions
    """
    questions: List[QuestionCreate] = Field(..., min_items=1, description="List of questions to upload")


class PaperConfig(BaseModel):
    """
    Configuration for generating a question paper
    """
    subject: str = Field(..., description="Subject name")
    college_name: str = Field(default="XYZ College", description="College name for the paper")
    exam_name: str = Field(default="End Semester Examination", description="Exam name")
    time_limit: str = Field(default="3 Hours", description="Time limit for exam")
    total_marks: int = Field(default=60, ge=60, le=100, description="Total marks")


class GeneratedPaper(BaseModel):
    """
    Schema for generated question paper
    """
    subject: str
    college_name: str
    exam_name: str
    time_limit: str
    total_marks: int
    part_a_questions: List[QuestionResponse]
    part_b_questions: List[List[QuestionResponse]]  # Each element is a pair of OR questions
    
    class Config:
        from_attributes = True
