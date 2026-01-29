# Question Paper Generator

A complete, production-ready software system for automatically generating academic question papers based on a question bank. Built with **React.js (Vite)** frontend and **Python FastAPI** backend.

## 🎯 Features

- **Question Bank Management**: Upload and manage questions via JSON or CSV
- **Intelligent Paper Generation**: Automatically generates papers following academic rules
- **Smart Distribution**: Balances questions across units and difficulty levels
- **Multiple Export Formats**: Download papers as PDF or Word documents
- **Comprehensive Dashboard**: View statistics and manage your question bank
- **User-Friendly Interface**: Intuitive web interface for easy interaction

## 📋 Paper Generation Rules

### Part A (2-Mark Questions)
- **10 questions** × **2 marks** each = **20 marks**
- Answer ALL questions
- Questions balanced across units and difficulty levels
- No question repetition

### Part B (10-Mark Questions with OR Choice)
- **6 question pairs** × **10 marks** each = **40 marks**
- Answer either **(a) OR (b)** for each question
- Each OR pair must have:
  - Same unit
  - Same marks (10)
  - Same difficulty level
- Balanced difficulty distribution
- No question repetition

### Total: 60 Marks (20 + 40)

## 🛠️ Tech Stack

### Backend
- **Framework**: Python FastAPI
- **ORM**: SQLAlchemy
- **Database**: SQLite
- **PDF Generation**: WeasyPrint
- **Word Generation**: python-docx

### Frontend
- **Framework**: React.js 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios

## 📁 Project Structure

```
qp-project/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── question.py          # SQLAlchemy Question model
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   └── question.py          # Pydantic validation schemas
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── questions.py         # Question management endpoints
│   │   │   └── papers.py            # Paper generation endpoints
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── paper_generator.py   # Core generation algorithm
│   │   │   └── export_service.py    # PDF/Word export logic
│   │   ├── templates/
│   │   ├── __init__.py
│   │   ├── database.py              # Database configuration
│   │   └── main.py                  # FastAPI app entry point
│   ├── requirements.txt
│   └── .gitignore
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx           # Navigation bar
│   │   │   └── Common.jsx           # Reusable UI components
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx        # Dashboard page
│   │   │   ├── UploadQuestions.jsx  # Question upload page
│   │   │   └── GenerateQuestionPaper.jsx  # Paper generation page
│   │   ├── services/
│   │   │   └── api.js              # API service layer
│   │   ├── hooks/
│   │   │   ├── usePaperGenerator.js # Paper generation hook
│   │   │   └── useQuestionBank.js   # Question bank hook
│   │   ├── App.jsx                  # Main app component
│   │   ├── main.jsx                 # React DOM entry point
│   │   └── index.css                # Global styles
│   ├── index.html
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── package.json
│   └── .gitignore
│
├── sample_questions.json            # Sample question bank
└── README.md                        # This file
```

## 🚀 Getting Started

### Prerequisites
- **Python 3.8+**
- **Node.js 16+** and **npm**
- **Git**

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **Linux/Mac**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the backend**:
   ```bash
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

   The API will be available at: **http://localhost:8000**
   - API Documentation: **http://localhost:8000/docs**
   - ReDoc: **http://localhost:8000/redoc**

### Frontend Setup

1. **Navigate to frontend directory** (in a new terminal):
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run the development server**:
   ```bash
   npm run dev
   ```

   The frontend will be available at: **http://localhost:3000**

## 📚 Using the Application

### Step 1: Upload Question Bank

1. Go to **Upload Questions** page
2. Choose upload method:
   - **JSON**: Paste questions as JSON array
   - **CSV**: Upload a CSV file
3. Sample questions are provided - click "Show Sample" to see format
4. Click "Upload Questions"

### Step 2: Check Dashboard

1. Go to **Dashboard** to view:
   - Total questions uploaded
   - Distribution by marks (2 and 10)
   - Difficulty distribution (easy, medium, hard)
   - Available units

### Step 3: Generate Question Paper

1. Go to **Generate Question Paper**
2. Fill in configuration:
   - **Subject Name**: Required (e.g., "Mathematics")
   - **College Name**: Optional (default: "XYZ College")
   - **Exam Name**: Optional (default: "End Semester Examination")
   - **Time Limit**: Optional (default: "3 Hours")
   - **Total Marks**: Auto-calculated (60 marks)
3. Click "Generate Paper"
4. Download as **PDF** or **Word** format

## 📖 API Endpoints

### Question Management

**POST** `/api/questions/bulk-upload`
- Upload questions via JSON
- Request body:
  ```json
  {
    "questions": [
      {
        "subject": "Mathematics",
        "question_text": "What is 2+2?",
        "marks": 2,
        "unit": "Unit 1",
        "difficulty": "easy"
      }
    ]
  }
  ```

**POST** `/api/questions/upload-csv`
- Upload questions via CSV file
- Form data: `file` (CSV file)

**GET** `/api/questions/`
- Get all questions with optional filters
- Query parameters:
  - `subject`: Filter by subject
  - `marks`: Filter by marks (2 or 10)
  - `difficulty`: Filter by difficulty (easy, medium, hard)

**DELETE** `/api/questions/`
- Delete all questions

**GET** `/api/questions/stats/summary`
- Get statistics about questions
- Query parameter: `subject` (optional)

### Paper Generation

**POST** `/api/papers/generate`
- Generate a question paper
- Request body:
  ```json
  {
    "subject": "Mathematics",
    "college_name": "XYZ College",
    "exam_name": "End Semester Examination",
    "time_limit": "3 Hours",
    "total_marks": 60
  }
  ```

**POST** `/api/papers/export-pdf`
- Generate and download paper as PDF
- Same request body as `/papers/generate`

**POST** `/api/papers/export-word`
- Generate and download paper as Word document
- Same request body as `/papers/generate`

**POST** `/api/papers/preview`
- Preview paper as HTML
- Same request body as `/papers/generate`

## 📝 Question Format

### JSON Format
```json
{
  "subject": "Mathematics",
  "question_text": "What is the derivative of x^2?",
  "marks": 2,
  "unit": "Unit 1: Calculus",
  "difficulty": "easy",
  "or_group": null
}
```

### CSV Format
```csv
subject,question_text,marks,unit,difficulty,or_group
Mathematics,"What is 2+2?",2,Unit 1,easy,
Mathematics,"Solve 2x^2 + 3x + 1 = 0",10,Unit 2,medium,group1
Mathematics,"Find the roots",10,Unit 2,medium,group1
```

### Field Descriptions

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `subject` | String | Yes | Subject name (e.g., "Mathematics") |
| `question_text` | String | Yes | The actual question |
| `marks` | Integer | Yes | Marks (must be 2 or 10) |
| `unit` | String | Yes | Unit/Chapter name (e.g., "Unit 1: Calculus") |
| `difficulty` | String | Yes | Difficulty level: `easy`, `medium`, or `hard` |
| `or_group` | String | No | Group ID for OR questions (leave empty/null if not applicable) |

## 🧮 Paper Generation Algorithm

The system uses an intelligent algorithm to generate papers:

### Part A Selection (10 two-mark questions)
1. Group questions by unit and difficulty
2. Balance selection across units and difficulties
3. Prioritize least recently used questions
4. Ensure no repetition

### Part B Selection (6 ten-mark OR pairs)
1. Group questions by unit, marks, and difficulty
2. Create pairs only from questions with identical unit and difficulty
3. Balance across difficulty levels
4. If strict matching unavailable, use fallback pairing
5. Ensure no question appears twice

## 📊 Sample Question Bank

A sample question bank with 20 Mathematics questions is provided in `sample_questions.json`:
- 10 two-mark questions (covering Units 1, 2, 3)
- 10 ten-mark questions (with OR groupings)
- Balanced difficulty distribution

### Loading Sample Data

1. Upload the sample questions:
   ```bash
   # Copy the JSON content from sample_questions.json
   # Go to Upload Questions page
   # Click "Show Sample" and "Load Sample"
   # Click "Upload Questions"
   ```

2. Or via API:
   ```bash
   curl -X POST http://localhost:8000/api/questions/bulk-upload \
     -H "Content-Type: application/json" \
     -d @sample_questions.json
   ```

## 🔧 Configuration

### Backend Configuration
Edit `backend/app/database.py` to modify:
- Database URL (default: `sqlite:///./question_bank.db`)
- SQLAlchemy settings

### Frontend Configuration
Edit `frontend/vite.config.js` to modify:
- Port (default: 3000)
- Backend API URL (default: http://localhost:8000)

## 🐛 Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check if port 8000 is available
- Verify all dependencies: `pip install -r requirements.txt`

### Frontend won't start
- Ensure Node.js 16+ is installed
- Delete `node_modules` and run `npm install` again
- Check if port 3000 is available

### CORS errors
- Ensure backend is running on http://localhost:8000
- Check CORS middleware in `backend/app/main.py`
- Update allowed origins if needed

### Paper generation fails
- Ensure at least 10 two-mark questions are in database
- Ensure at least 12 ten-mark questions are in database
- Check question format matches the schema

### PDF/Word export not working
- Verify WeasyPrint is installed: `pip install weasyprint`
- Verify python-docx is installed: `pip install python-docx`
- Check file permissions in download directory

## 📄 Sample API Requests

### Upload Questions
```bash
curl -X POST http://localhost:8000/api/questions/bulk-upload \
  -H "Content-Type: application/json" \
  -d '{
    "questions": [
      {
        "subject": "Mathematics",
        "question_text": "What is 2+2?",
        "marks": 2,
        "unit": "Unit 1",
        "difficulty": "easy"
      }
    ]
  }'
```

### Get Statistics
```bash
curl http://localhost:8000/api/questions/stats/summary?subject=Mathematics
```

### Generate Paper
```bash
curl -X POST http://localhost:8000/api/papers/generate \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Mathematics",
    "college_name": "XYZ College",
    "exam_name": "End Semester Examination",
    "time_limit": "3 Hours",
    "total_marks": 60
  }'
```

### Download PDF
```bash
curl -X POST http://localhost:8000/api/papers/export-pdf \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Mathematics",
    "college_name": "XYZ College",
    "exam_name": "End Semester Examination",
    "time_limit": "3 Hours",
    "total_marks": 60
  }' \
  --output question_paper.pdf
```

## 🎓 Academic Template

The generated question paper follows a standard academic format:

```
================================
    XYZ College
    End Semester Examination
    Mathematics
    Time: 3 Hours    |    Maximum Marks: 60
================================

PART A
Answer ALL questions. Each question carries 2 marks.

1. [2-mark question 1] [2]
2. [2-mark question 2] [2]
...
10. [2-mark question 10] [2]

PART B
Answer ALL questions. Each question carries 10 marks.
Answer either (a) OR (b) for each question.

1. (a) [10-mark question 1a] [10]
   OR
   (b) [10-mark question 1b] [10]
...
6. (a) [10-mark question 6a] [10]
   OR
   (b) [10-mark question 6b] [10]

--- END OF QUESTION PAPER ---
```

## 📦 Dependencies

### Backend
- fastapi==0.104.1
- uvicorn==0.24.0
- sqlalchemy==2.0.23
- python-multipart==0.0.6
- weasyprint==60.0
- python-docx==0.8.11
- pydantic==2.5.0
- pydantic-settings==2.1.0

### Frontend
- react==18.2.0
- react-dom==18.2.0
- axios==1.6.0
- tailwindcss==3.3.0
- vite==5.0.0

## 📄 License

This project is open source and available for educational and commercial use.

## 👨‍💻 Development

### Adding New Features

1. **Backend**: Add routes in `app/routes/`, models in `app/models/`
2. **Frontend**: Add pages in `src/pages/`, components in `src/components/`
3. **Services**: Add business logic in respective `services/` directories

### Code Quality

- Clean, readable code with comments
- No placeholder code or TODOs
- Follows PEP 8 (Python) and JavaScript best practices
- Production-ready configuration

## 📞 Support

For issues or questions:
1. Check the **Troubleshooting** section
2. Review API documentation at `http://localhost:8000/docs`
3. Check sample usage in this README

## 🎉 Ready to Use!

The system is fully functional and production-ready. Start by uploading a question bank and generating your first paper!

---

**Version**: 1.0.0  
**Last Updated**: January 2024
