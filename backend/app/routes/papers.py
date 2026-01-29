"""
Routes for question paper generation and export
"""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from sqlalchemy.orm import Session
import io

from app.database import get_db
from app.schemas.question import PaperConfig, GeneratedPaper, QuestionResponse
from app.services.paper_generator import PaperGenerator
from app.services.export_service import ExportService

router = APIRouter(prefix="/api/papers", tags=["papers"])


@router.post("/generate", response_model=GeneratedPaper)
def generate_question_paper(
    config: PaperConfig,
    db: Session = Depends(get_db)
):
    """
    Generate a question paper based on the provided configuration
    
    Request body:
    {
        "subject": "Mathematics",
        "college_name": "XYZ College",
        "exam_name": "End Semester Examination",
        "time_limit": "3 Hours",
        "total_marks": 60
    }
    
    Response:
    {
        "subject": "Mathematics",
        "college_name": "XYZ College",
        "exam_name": "End Semester Examination",
        "time_limit": "3 Hours",
        "total_marks": 60,
        "part_a_questions": [...],
        "part_b_questions": [[...], [...], ...]
    }
    """
    try:
        # Initialize paper generator
        generator = PaperGenerator(db, config.subject)
        
        # Generate paper
        part_a, part_b = generator.generate_paper()
        
        # Convert to response format
        part_a_responses = [
            QuestionResponse.model_validate(q) for q in part_a
        ]
        
        part_b_responses = [
            [
                QuestionResponse.model_validate(q1),
                QuestionResponse.model_validate(q2)
            ]
            for q1, q2 in part_b
        ]
        
        return GeneratedPaper(
            subject=config.subject,
            college_name=config.college_name,
            exam_name=config.exam_name,
            time_limit=config.time_limit,
            total_marks=config.total_marks,
            part_a_questions=part_a_responses,
            part_b_questions=part_b_responses
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating paper: {str(e)}")


@router.post("/export-pdf")
def export_pdf(
    config: PaperConfig,
    db: Session = Depends(get_db)
):
    """
    Generate question paper and export as PDF
    
    Returns PDF file for download
    """
    try:
        # Generate paper
        generator = PaperGenerator(db, config.subject)
        part_a, part_b = generator.generate_paper()
        
        # Generate HTML
        html = ExportService.generate_html(
            part_a_questions=part_a,
            part_b_questions=part_b,
            subject=config.subject,
            college_name=config.college_name,
            exam_name=config.exam_name,
            time_limit=config.time_limit,
            total_marks=config.total_marks
        )
        
        # Convert to PDF
        pdf_content = ExportService.generate_pdf(html)
        
        return StreamingResponse(
            io.BytesIO(pdf_content),
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=question_paper_{config.subject}.pdf"
            }
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating PDF: {str(e)}")


@router.post("/export-word")
def export_word(
    config: PaperConfig,
    db: Session = Depends(get_db)
):
    """
    Generate question paper and export as Word document
    
    Returns Word file for download
    """
    try:
        # Generate paper
        generator = PaperGenerator(db, config.subject)
        part_a, part_b = generator.generate_paper()
        
        # Generate Word document
        word_content = ExportService.generate_word(
            part_a_questions=part_a,
            part_b_questions=part_b,
            subject=config.subject,
            college_name=config.college_name,
            exam_name=config.exam_name,
            time_limit=config.time_limit,
            total_marks=config.total_marks
        )
        
        return StreamingResponse(
            io.BytesIO(word_content),
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={
                "Content-Disposition": f"attachment; filename=question_paper_{config.subject}.docx"
            }
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating Word document: {str(e)}")


@router.post("/preview")
def preview_paper(
    config: PaperConfig,
    db: Session = Depends(get_db)
):
    """
    Generate question paper preview as HTML
    """
    try:
        # Generate paper
        generator = PaperGenerator(db, config.subject)
        part_a, part_b = generator.generate_paper()
        
        # Generate HTML
        html = ExportService.generate_html(
            part_a_questions=part_a,
            part_b_questions=part_b,
            subject=config.subject,
            college_name=config.college_name,
            exam_name=config.exam_name,
            time_limit=config.time_limit,
            total_marks=config.total_marks
        )
        
        return {
            "status": "success",
            "html": html
        }
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating preview: {str(e)}")
