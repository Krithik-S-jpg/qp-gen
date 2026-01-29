"""
Service for exporting question papers to PDF and Word formats
"""

from typing import List, Tuple
from app.models.question import Question
from jinja2 import Template
import io
from pathlib import Path


HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            color: #333;
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 2px solid #333;
            padding-bottom: 20px;
        }
        .college-name {
            font-size: 18px;
            font-weight: bold;
            margin-bottom: 10px;
        }
        .exam-info {
            font-size: 14px;
            margin: 5px 0;
        }
        .subject-name {
            font-size: 16px;
            font-weight: bold;
            margin: 10px 0;
        }
        .time-marks {
            display: flex;
            justify-content: space-between;
            margin-top: 15px;
            font-weight: bold;
        }
        .part {
            margin-top: 30px;
            page-break-inside: avoid;
        }
        .part-title {
            font-size: 14px;
            font-weight: bold;
            margin-bottom: 15px;
            text-decoration: underline;
        }
        .part-instruction {
            font-size: 12px;
            margin-bottom: 20px;
            font-style: italic;
        }
        .question {
            margin-bottom: 20px;
            page-break-inside: avoid;
        }
        .question-number {
            font-weight: bold;
            display: inline-block;
            min-width: 30px;
        }
        .question-text {
            display: inline;
        }
        .question-marks {
            float: right;
            font-weight: bold;
            color: #666;
        }
        .or-separator {
            text-align: center;
            font-weight: bold;
            margin: 10px 0;
            color: #666;
        }
        .footer {
            margin-top: 40px;
            text-align: right;
            font-size: 12px;
        }
        @media print {
            body {
                margin: 20px;
            }
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="college-name">{{ college_name }}</div>
        <div class="exam-info">{{ exam_name }}</div>
        <div class="subject-name">{{ subject_name }}</div>
        <div class="time-marks">
            <span>Time: {{ time_limit }}</span>
            <span>Maximum Marks: {{ total_marks }}</span>
        </div>
    </div>
    
    <!-- PART A -->
    <div class="part">
        <div class="part-title">PART A</div>
        <div class="part-instruction">Answer ALL questions. Each question carries 2 marks.</div>
        
        {% for question in part_a_questions %}
        <div class="question">
            <span class="question-number">{{ loop.index }}.</span>
            <span class="question-text">{{ question.question_text }}</span>
            <span class="question-marks">[2]</span>
        </div>
        {% endfor %}
    </div>
    
    <!-- PART B -->
    <div class="part">
        <div class="part-title">PART B</div>
        <div class="part-instruction">Answer ALL questions. Each question carries 10 marks. Answer either (a) OR (b) for each question.</div>
        
        {% for pair in part_b_questions %}
        <div class="question">
            <span class="question-number">{{ loop.index }}.</span>
            <span class="question-text">(a) {{ pair[0].question_text }}</span>
            <span class="question-marks">[10]</span>
        </div>
        <div class="or-separator">OR</div>
        <div class="question">
            <span class="question-number"></span>
            <span class="question-text">(b) {{ pair[1].question_text }}</span>
            <span class="question-marks">[10]</span>
        </div>
        {% endfor %}
    </div>
    
    <div class="footer">
        <p>--- END OF QUESTION PAPER ---</p>
    </div>
</body>
</html>
"""


class ExportService:
    """
    Service for exporting question papers to different formats
    """
    
    @staticmethod
    def generate_html(
        part_a_questions: List[Question],
        part_b_questions: List[List[Question]],
        subject: str,
        college_name: str,
        exam_name: str,
        time_limit: str,
        total_marks: int
    ) -> str:
        """
        Generate HTML representation of the question paper
        
        Args:
            part_a_questions: List of 10 two-mark questions
            part_b_questions: List of 6 OR question pairs
            subject: Subject name
            college_name: College name
            exam_name: Exam name
            time_limit: Time limit string
            total_marks: Total marks
            
        Returns:
            HTML string
        """
        template = Template(HTML_TEMPLATE)
        html = template.render(
            part_a_questions=part_a_questions,
            part_b_questions=part_b_questions,
            subject_name=subject,
            college_name=college_name,
            exam_name=exam_name,
            time_limit=time_limit,
            total_marks=total_marks
        )
        return html
    
    @staticmethod
    def generate_pdf(
        html_content: str,
        filename: str = "question_paper.pdf"
    ) -> bytes:
        """
        Convert HTML to PDF using WeasyPrint
        
        Args:
            html_content: HTML string
            filename: Output filename (used for metadata)
            
        Returns:
            PDF file content as bytes
        """
        try:
            from weasyprint import HTML, CSS
            from io import BytesIO
            
            # Create PDF from HTML string
            pdf_bytes = HTML(string=html_content).write_pdf()
            return pdf_bytes
        
        except ImportError:
            raise ImportError("WeasyPrint is not installed. Install with: pip install weasyprint")
    
    @staticmethod
    def generate_word(
        part_a_questions: List[Question],
        part_b_questions: List[List[Question]],
        subject: str,
        college_name: str,
        exam_name: str,
        time_limit: str,
        total_marks: int
    ) -> bytes:
        """
        Generate a Word document from question paper data
        
        Args:
            part_a_questions: List of 10 two-mark questions
            part_b_questions: List of 6 OR question pairs
            subject: Subject name
            college_name: College name
            exam_name: Exam name
            time_limit: Time limit string
            total_marks: Total marks
            
        Returns:
            Word document content as bytes
        """
        try:
            from docx import Document
            from docx.shared import Pt, Inches, RGBColor
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            from io import BytesIO
            
            # Create document
            doc = Document()
            
            # Add header
            header_table = doc.add_table(rows=1, cols=1)
            header_table.alignment = WD_ALIGN_PARAGRAPH.CENTER
            header_cell = header_table.rows[0].cells[0]
            
            # College name
            p = header_cell.paragraphs[0]
            p.text = college_name
            p.style = 'Heading 1'
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # Exam name
            p = header_cell.add_paragraph(exam_name)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.style = 'Heading 2'
            
            # Subject
            p = header_cell.add_paragraph(subject)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.style = 'Heading 2'
            
            # Time and marks
            p = header_cell.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(f"Time: {time_limit}     |     Maximum Marks: {total_marks}")
            run.bold = True
            
            doc.add_paragraph()  # Spacing
            
            # PART A
            doc.add_heading('PART A', level=2)
            doc.add_paragraph('Answer ALL questions. Each question carries 2 marks.', style='Normal')
            
            for idx, question in enumerate(part_a_questions, 1):
                p = doc.add_paragraph()
                run = p.add_run(f"{idx}. {question.question_text}")
                run.bold = False
                
                # Add marks on the right
                marks_run = p.add_run("  [2]")
                marks_run.font.size = Pt(10)
                marks_run.font.color.rgb = RGBColor(100, 100, 100)
            
            doc.add_paragraph()  # Spacing
            
            # PART B
            doc.add_heading('PART B', level=2)
            doc.add_paragraph('Answer ALL questions. Each question carries 10 marks. Answer either (a) OR (b) for each question.', style='Normal')
            
            for idx, pair in enumerate(part_b_questions, 1):
                # Question (a)
                p = doc.add_paragraph()
                run = p.add_run(f"{idx}. (a) {pair[0].question_text}")
                run.bold = False
                marks_run = p.add_run("  [10]")
                marks_run.font.size = Pt(10)
                marks_run.font.color.rgb = RGBColor(100, 100, 100)
                
                # OR separator
                or_p = doc.add_paragraph('OR', style='Normal')
                or_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                or_run = or_p.runs[0]
                or_run.font.size = Pt(11)
                or_run.bold = True
                
                # Question (b)
                p = doc.add_paragraph()
                run = p.add_run(f"    (b) {pair[1].question_text}")
                run.bold = False
                marks_run = p.add_run("  [10]")
                marks_run.font.size = Pt(10)
                marks_run.font.color.rgb = RGBColor(100, 100, 100)
            
            # Footer
            doc.add_paragraph()
            footer_p = doc.add_paragraph('--- END OF QUESTION PAPER ---')
            footer_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            
            # Save to bytes
            output = BytesIO()
            doc.save(output)
            output.seek(0)
            return output.getvalue()
        
        except ImportError:
            raise ImportError("python-docx is not installed. Install with: pip install python-docx")
