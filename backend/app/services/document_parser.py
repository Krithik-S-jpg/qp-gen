"""
Document parsing service for PDF, Word, and Excel files
"""

import pypdf
from docx import Document as DocxDocument
import openpyxl
import re
from typing import List, Dict, Any
from io import BytesIO


class DocumentParser:
    """Parse questions from PDF, Word, and Excel documents"""

    @staticmethod
    def parse_pdf(file_content: bytes) -> str:
        """Extract text from PDF"""
        pdf_reader = pypdf.PdfReader(BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text

    @staticmethod
    def parse_word(file_content: bytes) -> str:
        """Extract text from Word document"""
        doc = DocxDocument(BytesIO(file_content))
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text

    @staticmethod
    def parse_excel(file_content: bytes) -> str:
        """Extract text from Excel file"""
        workbook = openpyxl.load_workbook(BytesIO(file_content))
        text = ""
        for sheet in workbook.sheetnames:
            ws = workbook[sheet]
            for row in ws.iter_rows(values_only=True):
                text += " | ".join(str(cell) if cell else "" for cell in row) + "\n"
        return text

    @staticmethod
    def extract_questions(text: str, subject: str) -> List[Dict[str, Any]]:
        """
        Extract structured questions from parsed text
        
        Expected format in document:
        Question text | marks | unit | difficulty | or_group (optional)
        
        Example:
        What is 2+2? | 2 | Unit 1 | Easy | 
        Explain quantum mechanics | 10 | Unit 2 | Hard | Group1
        """
        questions = []
        lines = text.strip().split('\n')
        
        for line_num, line in enumerate(lines):
            line = line.strip()
            if not line or line.startswith('#'):  # Skip empty and comment lines
                continue
            
            # Try to parse the line
            try:
                # Split by pipe delimiter
                parts = [p.strip() for p in line.split('|')]
                
                if len(parts) < 4:
                    continue  # Skip lines that don't have minimum required fields
                
                question_text = parts[0]
                
                if not question_text or len(question_text) < 5:
                    continue  # Skip short or empty questions
                
                try:
                    marks = int(parts[1])
                except (ValueError, IndexError):
                    continue
                
                unit = parts[2] if len(parts) > 2 else "General"
                difficulty = parts[3].lower() if len(parts) > 3 else "medium"
                or_group = parts[4] if len(parts) > 4 and parts[4].strip() else None
                
                # Validate marks
                if marks not in [2, 10]:
                    continue
                
                # Validate difficulty
                if difficulty not in ['easy', 'medium', 'hard']:
                    difficulty = 'medium'
                
                questions.append({
                    'subject': subject,
                    'question_text': question_text,
                    'marks': marks,
                    'unit': unit,
                    'difficulty': difficulty,
                    'or_group': or_group
                })
            except Exception as e:
                # Skip malformed lines
                continue
        
        return questions

    @staticmethod
    def parse_document(file_content: bytes, file_type: str, subject: str) -> List[Dict[str, Any]]:
        """
        Parse document and extract questions
        
        Args:
            file_content: Raw file bytes
            file_type: Type of file ('pdf', 'word', 'excel')
            subject: Subject name for questions
        
        Returns:
            List of extracted questions
        """
        # Extract text based on file type
        if file_type.lower() == 'pdf':
            text = DocumentParser.parse_pdf(file_content)
        elif file_type.lower() == 'word':
            text = DocumentParser.parse_word(file_content)
        elif file_type.lower() == 'excel':
            text = DocumentParser.parse_excel(file_content)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")
        
        # Extract questions from text
        questions = DocumentParser.extract_questions(text, subject)
        
        if not questions:
            raise ValueError("No valid questions found in document. Ensure each line has: Question | Marks | Unit | Difficulty | (optional) OR Group")
        
        return questions
