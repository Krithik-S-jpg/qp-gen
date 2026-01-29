# Quick Start Guide - Question Paper Generator

## ⚡ 5-Minute Setup

### Terminal 1: Start Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Backend runs at: **http://localhost:8000**

---

### Terminal 2: Start Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: **http://localhost:3000**

---

## 📋 Quick Workflow

### 1. Upload Sample Questions
- Go to **Upload Questions** page
- Click **Show Sample** → **Load Sample**
- Click **Upload Questions**
- ✅ 20 sample Math questions loaded!

### 2. Check Dashboard
- Go to **Dashboard**
- See stats: 20 total questions, 10 two-mark, 10 ten-mark
- See difficulty distribution
- See available units

### 3. Generate Your First Paper
- Go to **Generate Question Paper**
- Enter Subject: `Mathematics`
- Click **Generate Paper**
- See the generated paper with:
  - 10 two-mark questions (Part A)
  - 6 ten-mark OR pairs (Part B)
- Download as **PDF** or **Word**

---

## 📚 What You Get

✅ **Complete Backend**
- FastAPI server with all endpoints
- SQLAlchemy ORM with SQLite database
- Intelligent question paper generation algorithm
- PDF generation (WeasyPrint)
- Word generation (python-docx)
- CSV/JSON import

✅ **Complete Frontend**
- React.js with Vite
- Tailwind CSS styling
- Upload page (JSON & CSV)
- Dashboard with statistics
- Paper generation & download
- Responsive design

✅ **Documentation**
- Comprehensive README
- API documentation (Swagger at /docs)
- Sample question bank
- This quick start guide

---

## 🎯 Generation Rules (Auto-Enforced)

**Part A**: 10 questions × 2 marks = 20 marks
- Balanced across units
- Balanced difficulty
- No repeats

**Part B**: 6 OR pairs × 10 marks = 40 marks
- Each pair same unit, marks, difficulty
- Balanced distribution
- No repeats

**Total**: 60 marks

---

## 🔗 Key URLs

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- API ReDoc: http://localhost:8000/redoc

---

## 📝 API Quick Reference

### Upload Questions
```bash
POST http://localhost:8000/api/questions/bulk-upload
Content-Type: application/json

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

### Generate Paper
```bash
POST http://localhost:8000/api/papers/generate
Content-Type: application/json

{
  "subject": "Mathematics",
  "college_name": "XYZ College",
  "exam_name": "End Semester Examination",
  "time_limit": "3 Hours",
  "total_marks": 60
}
```

### Get Stats
```bash
GET http://localhost:8000/api/questions/stats/summary
```

---

## 🐛 Common Issues

| Issue | Solution |
|-------|----------|
| Port 8000 in use | Kill process or change port in code |
| Port 3000 in use | Kill process or change port in vite.config.js |
| CORS error | Backend CORS is configured in main.py |
| PDF not working | `pip install weasyprint` |
| Word not working | `pip install python-docx` |
| No questions error | Upload sample questions first |

---

## 🎨 System Architecture

```
┌─────────────────────────────────────────────┐
│          React Frontend (Vite)              │
│  Dashboard | Upload | Generate | Download   │
└────────────────────┬────────────────────────┘
                     │ HTTP/JSON
                     ↓
┌─────────────────────────────────────────────┐
│         FastAPI Backend                     │
│  ┌─────────────────────────────────────┐   │
│  │ Routes: Questions, Papers           │   │
│  ├─────────────────────────────────────┤   │
│  │ Services: Generator, Export         │   │
│  ├─────────────────────────────────────┤   │
│  │ Models: Question ORM                │   │
│  ├─────────────────────────────────────┤   │
│  │ Database: SQLite                    │   │
│  └─────────────────────────────────────┘   │
└─────────────────────────────────────────────┘
```

---

## 📂 Project Files Created

### Backend (18 files)
- ✅ `app/main.py` - FastAPI application
- ✅ `app/database.py` - SQLAlchemy setup
- ✅ `app/models/question.py` - Question model
- ✅ `app/schemas/question.py` - Pydantic schemas
- ✅ `app/routes/questions.py` - Question endpoints
- ✅ `app/routes/papers.py` - Paper endpoints
- ✅ `app/services/paper_generator.py` - Generation algorithm
- ✅ `app/services/export_service.py` - PDF/Word export
- ✅ `requirements.txt` - Dependencies
- ✅ `.gitignore` - Git configuration

### Frontend (14 files)
- ✅ `src/App.jsx` - Main component
- ✅ `src/main.jsx` - Entry point
- ✅ `src/index.css` - Tailwind styles
- ✅ `src/components/Navbar.jsx` - Navigation
- ✅ `src/components/Common.jsx` - Reusable components
- ✅ `src/pages/Dashboard.jsx` - Dashboard page
- ✅ `src/pages/UploadQuestions.jsx` - Upload page
- ✅ `src/pages/GenerateQuestionPaper.jsx` - Generation page
- ✅ `src/services/api.js` - API integration
- ✅ `src/hooks/usePaperGenerator.js` - Generation hook
- ✅ `src/hooks/useQuestionBank.js` - Question bank hook
- ✅ `index.html` - HTML entry point
- ✅ `package.json` - Node dependencies
- ✅ `vite.config.js` - Vite configuration
- ✅ `tailwind.config.js` - Tailwind config
- ✅ `postcss.config.js` - PostCSS config
- ✅ `.gitignore` - Git configuration

### Root Files
- ✅ `README.md` - Comprehensive documentation
- ✅ `sample_questions.json` - 20 sample questions
- ✅ `QUICKSTART.md` - This file

---

## ✨ Features Implemented

### Backend Features
- ✅ Question bank CRUD operations
- ✅ CSV/JSON bulk upload
- ✅ Database with SQLAlchemy ORM
- ✅ Intelligent paper generation algorithm
- ✅ Unit and difficulty balancing
- ✅ OR question pairing
- ✅ PDF export with WeasyPrint
- ✅ Word export with python-docx
- ✅ HTML preview generation
- ✅ Statistics and filtering
- ✅ Full API documentation (Swagger)

### Frontend Features
- ✅ Responsive React components
- ✅ Tailwind CSS styling
- ✅ Question upload (JSON & CSV)
- ✅ Dashboard with statistics
- ✅ Paper generation form
- ✅ Paper preview
- ✅ PDF download
- ✅ Word download
- ✅ Error handling & validation
- ✅ Loading states
- ✅ Success notifications

---

## 🎓 Next Steps (Optional)

1. **Add more questions** for different subjects
2. **Customize template** in `export_service.py`
3. **Add authentication** to API
4. **Deploy to production** (Heroku, AWS, etc.)
5. **Add database backups**
6. **Add question editing** in frontend
7. **Add paper history** tracking

---

## 💾 Sample Data

20 Mathematics questions are pre-loaded in `sample_questions.json`:

**Coverage:**
- Unit 1: Calculus (6 questions)
- Unit 2: Functions (4 questions)
- Unit 3: Algebra (10 questions)

**Difficulty:**
- Easy: 6 questions
- Medium: 8 questions
- Hard: 6 questions

**By Marks:**
- 2-mark: 10 questions
- 10-mark: 10 questions (organized as 5 OR pairs)

---

## 🚀 Production Checklist

Before deploying to production:
- [ ] Change CORS allowed origins in `backend/app/main.py`
- [ ] Set strong database password if using MySQL/PostgreSQL
- [ ] Configure environment variables
- [ ] Set up SSL/HTTPS
- [ ] Enable API authentication/authorization
- [ ] Set up database backups
- [ ] Configure logging
- [ ] Test all features end-to-end
- [ ] Set up monitoring and alerting
- [ ] Document deployment procedure

---

**Enjoy using Question Paper Generator! 🎉**

For full documentation, see `README.md`
