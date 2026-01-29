"""
Routes for question bank management
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
import json
import csv
import io

from app.database import get_db
from app.models.question import Question
from app.schemas.question import QuestionCreate, QuestionResponse, BulkUploadRequest
from app.services.document_parser import DocumentParser

router = APIRouter(prefix="/api/questions", tags=["questions"])


@router.post("/bulk-upload", response_model=dict)
async def bulk_upload_questions(
    request: BulkUploadRequest,
    db: Session = Depends(get_db)
):
    """
    Bulk upload questions from JSON format
    
    Expected format:
    {
        "questions": [
            {
                "subject": "Mathematics",
                "question_text": "What is 2+2?",
                "marks": 2,
                "unit": "Unit 1",
                "difficulty": "easy"
            },
            ...
        ]
    }
    """
    try:
        created_count = 0
        
        for q_data in request.questions:
            # Create question object
            db_question = Question(
                subject=q_data.subject,
                question_text=q_data.question_text,
                marks=q_data.marks,
                unit=q_data.unit,
                difficulty=q_data.difficulty,
                or_group=q_data.or_group
            )
            db.add(db_question)
            created_count += 1
        
        db.commit()
        
        return {
            "status": "success",
            "message": f"Successfully uploaded {created_count} questions",
            "count": created_count
        }
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/upload-csv")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload questions from CSV file
    
    CSV format:
    subject,question_text,marks,unit,difficulty,or_group
    Mathematics,"What is 2+2?",2,Unit 1,easy,
    """
    try:
        content = await file.read()
        stream = io.StringIO(content.decode('utf-8'))
        csv_reader = csv.DictReader(stream)
        
        created_count = 0
        
        for row in csv_reader:
            # Validate required fields
            if not all(k in row for k in ['subject', 'question_text', 'marks', 'unit', 'difficulty']):
                raise ValueError(f"Missing required fields in row: {row}")
            
            db_question = Question(
                subject=row['subject'].strip(),
                question_text=row['question_text'].strip(),
                marks=int(row['marks']),
                unit=row['unit'].strip(),
                difficulty=row['difficulty'].strip(),
                or_group=row.get('or_group', '').strip() or None
            )
            db.add(db_question)
            created_count += 1
        
        db.commit()
        
        return {
            "status": "success",
            "message": f"Successfully uploaded {created_count} questions from CSV",
            "count": created_count
        }
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[QuestionResponse])
def get_all_questions(
    subject: str = None,
    marks: int = None,
    difficulty: str = None,
    db: Session = Depends(get_db)
):
    """
    Get all questions with optional filtering
    
    Query parameters:
    - subject: Filter by subject name
    - marks: Filter by marks (2 or 10)
    - difficulty: Filter by difficulty (easy, medium, hard)
    """
    query = db.query(Question)
    
    if subject:
        query = query.filter(Question.subject == subject)
    
    if marks:
        query = query.filter(Question.marks == marks)
    
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    
    questions = query.all()
    return questions


@router.get("/{question_id}", response_model=QuestionResponse)
def get_question(question_id: int, db: Session = Depends(get_db)):
    """
    Get a specific question by ID
    """
    question = db.query(Question).filter(Question.id == question_id).first()
    
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    return question


@router.delete("/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    """
    Delete a question by ID
    """
    question = db.query(Question).filter(Question.id == question_id).first()
    
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    db.delete(question)
    db.commit()
    
    return {"status": "success", "message": "Question deleted"}


@router.delete("/")
def delete_all_questions(db: Session = Depends(get_db)):
    """
    Delete all questions (use with caution)
    """
    db.query(Question).delete()
    db.commit()
    
    return {"status": "success", "message": "All questions deleted"}


@router.get("/stats/summary", response_model=dict)
def get_question_stats(
    subject: str = None,
    db: Session = Depends(get_db)
):
    """
    Get statistics about questions
    """
    query = db.query(Question)
    
    if subject:
        query = query.filter(Question.subject == subject)
    
    all_questions = query.all()
    
    two_mark_count = len([q for q in all_questions if q.marks == 2])
    ten_mark_count = len([q for q in all_questions if q.marks == 10])
    
    difficulty_count = {
        "easy": len([q for q in all_questions if q.difficulty == "easy"]),
        "medium": len([q for q in all_questions if q.difficulty == "medium"]),
        "hard": len([q for q in all_questions if q.difficulty == "hard"])
    }
    
    units = list(set([q.unit for q in all_questions]))
    
    return {
        "total_questions": len(all_questions),
        "two_mark_questions": two_mark_count,
        "ten_mark_questions": ten_mark_count,
        "difficulty_distribution": difficulty_count,
        "units": units,
        "total_units": len(units)
    }


@router.post("/upload-document", response_model=dict)
async def upload_document(
    file: UploadFile = File(...),
    subject: str = None,
    file_type: str = None,
    db: Session = Depends(get_db)
):
    """
    Upload questions from PDF, Word, or Excel document
    
    Expected file content format (one question per line):
    Question text | marks | unit | difficulty | (optional) or_group
    
    Example:
    What is 2+2? | 2 | Unit 1 | Easy |
    Explain photosynthesis | 10 | Unit 2 | Medium | GroupA
    """
    try:
        if not subject:
            raise HTTPException(status_code=400, detail="Subject name is required")
        
        # Determine file type from filename if not provided
        if not file_type:
            filename_lower = file.filename.lower()
            if filename_lower.endswith('.pdf'):
                file_type = 'pdf'
            elif filename_lower.endswith('.docx'):
                file_type = 'word'
            elif filename_lower.endswith(('.xlsx', '.xls')):
                file_type = 'excel'
            else:
                raise HTTPException(status_code=400, detail="Could not determine file type. Please specify file_type parameter.")
        
        # Read file content
        file_content = await file.read()
        
        # Parse document and extract questions
        questions_data = DocumentParser.parse_document(file_content, file_type, subject)
        
        # Add questions to database
        created_count = 0
        for q_data in questions_data:
            db_question = Question(
                subject=q_data['subject'],
                question_text=q_data['question_text'],
                marks=q_data['marks'],
                unit=q_data['unit'],
                difficulty=q_data['difficulty'],
                or_group=q_data.get('or_group')
            )
            db.add(db_question)
            created_count += 1
        
        db.commit()
        
        return {
            "status": "success",
            "message": f"Successfully uploaded {created_count} questions from {file.filename}",
            "count": created_count,
            "file_type": file_type
        }
    
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Failed to parse document: {str(e)}")

