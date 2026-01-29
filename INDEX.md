# Question Paper Generator - Project Index

## 📍 START HERE

Welcome to the Question Paper Generator! This is your entry point to understand and use the complete system.

---

## 🚀 GETTING STARTED (Choose Your Path)

### Path 1: "I want to run it NOW!" ⚡
→ Read: **[QUICKSTART.md](QUICKSTART.md)** (5 minutes)
- Fastest setup guide
- Copy-paste commands
- Immediate results

### Path 2: "I want to understand everything" 📚
→ Read: **[README.md](README.md)** (30 minutes)
- Comprehensive documentation
- All features explained
- API reference
- Troubleshooting

### Path 3: "I want to see what was built" 🏗️
→ Read: **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** (15 minutes)
- Complete file listing
- Architecture overview
- Code statistics
- Implementation details

### Path 4: "Just give me the summary!" 📋
→ Read: **[DELIVERY_SUMMARY.md](DELIVERY_SUMMARY.md)** (10 minutes)
- What you received
- Key features
- Quick examples
- File locations

---

## 📁 PROJECT STRUCTURE

```
qp-project/
├── 📖 README.md                 ← Complete guide
├── ⚡ QUICKSTART.md             ← 5-min setup
├── 📋 PROJECT_STRUCTURE.md      ← Technical details
├── 📄 DELIVERY_SUMMARY.md       ← Overview
│
├── 📂 backend/                  ← Python FastAPI
│   ├── app/
│   │   ├── main.py             ← FastAPI app
│   │   ├── database.py         ← SQLite setup
│   │   ├── models/             ← Database models
│   │   ├── schemas/            ← Data validation
│   │   ├── routes/             ← API endpoints
│   │   └── services/           ← Business logic
│   └── requirements.txt        ← Dependencies
│
├── 📂 frontend/                 ← React.js + Vite
│   ├── src/
│   │   ├── App.jsx             ← Main component
│   │   ├── components/         ← UI components
│   │   ├── pages/              ← Pages (Dashboard, Upload, Generate)
│   │   ├── services/           ← API client
│   │   └── hooks/              ← React hooks
│   └── package.json            ← Dependencies
│
└── 📊 sample_questions.json     ← 20 sample questions
```

---

## 🎯 QUICK REFERENCE

### Core URLs
| Component | URL |
|-----------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

### Key Files for Developers

**Backend Configuration**
- [app/main.py](backend/app/main.py) - FastAPI setup
- [app/database.py](backend/app/database.py) - Database config
- [requirements.txt](backend/requirements.txt) - Python packages

**Frontend Configuration**
- [package.json](frontend/package.json) - Node packages
- [vite.config.js](frontend/vite.config.js) - Vite config
- [tailwind.config.js](frontend/tailwind.config.js) - CSS config

**Business Logic**
- [paper_generator.py](backend/app/services/paper_generator.py) - Generation algorithm
- [export_service.py](backend/app/services/export_service.py) - PDF/Word export

**API Endpoints**
- [routes/questions.py](backend/app/routes/questions.py) - Question endpoints
- [routes/papers.py](backend/app/routes/papers.py) - Paper endpoints

---

## 📚 DOCUMENTATION MAP

### For Getting Started
1. **New to project?** → [QUICKSTART.md](QUICKSTART.md)
2. **Want details?** → [README.md](README.md)
3. **Need tech info?** → [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

### For Understanding Features
- **Question Management** → README.md → "Using the Application" → Step 1
- **Paper Generation** → README.md → "Question Paper Rules"
- **API Reference** → README.md → "API Endpoints"
- **Algorithm Details** → README.md → "Paper Generation Algorithm"

### For Development
- **Backend Setup** → README.md → "Backend Setup"
- **Frontend Setup** → README.md → "Frontend Setup"
- **Code Structure** → PROJECT_STRUCTURE.md → "Backend Files"
- **File Listing** → PROJECT_STRUCTURE.md → "Full Directory Tree"

### For Troubleshooting
- **Quick fixes** → QUICKSTART.md → "Common Issues"
- **Detailed help** → README.md → "Troubleshooting"

---

## ⚡ COMMAND CHEATSHEET

### Backend Commands
```bash
# Setup
cd backend
python -m venv venv
venv\Scripts\activate

# Install & Run
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Frontend Commands
```bash
# Setup
cd frontend
npm install

# Development
npm run dev

# Build
npm run build
```

### Sample Data
```bash
# Upload via API (from root directory)
curl -X POST http://localhost:8000/api/questions/bulk-upload \
  -H "Content-Type: application/json" \
  -d @sample_questions.json
```

---

## 🎓 KEY CONCEPTS

### Paper Generation
- **Part A**: 10 questions × 2 marks = 20 marks
- **Part B**: 6 pairs × 10 marks = 40 marks
- **Algorithm**: Intelligent selection with balancing
- **Details**: See [README.md](README.md) → "Paper Generation Algorithm"

### Question Format
```json
{
  "subject": "Mathematics",
  "question_text": "What is the derivative of x^2?",
  "marks": 2,
  "unit": "Unit 1: Calculus",
  "difficulty": "easy"
}
```

### API Pattern
- **Upload**: POST /api/questions/bulk-upload
- **Generate**: POST /api/papers/generate
- **Export**: POST /api/papers/export-pdf or export-word

---

## 📊 WHAT'S INCLUDED

### ✅ Backend
- 10 Python files (~1,800 lines)
- 11 API endpoints
- Generation algorithm
- PDF & Word export
- SQLite database

### ✅ Frontend
- 14 JavaScript files (~1,500 lines)
- Dashboard with stats
- Upload interface
- Paper generation UI
- Responsive design

### ✅ Documentation
- 4 markdown files (~1,100 lines)
- Code comments throughout
- API examples
- Setup guides

### ✅ Sample Data
- 20 Math questions
- CSV and JSON examples
- Ready to load and test

---

## 🔍 FEATURE MATRIX

| Feature | Backend | Frontend | Status |
|---------|---------|----------|--------|
| Question Upload | ✅ POST /bulk-upload | ✅ UI Form | ✅ Complete |
| CSV Import | ✅ POST /upload-csv | ✅ File Input | ✅ Complete |
| Dashboard | ✅ GET /stats/summary | ✅ Page Component | ✅ Complete |
| Paper Generation | ✅ POST /generate | ✅ Form & Preview | ✅ Complete |
| PDF Export | ✅ POST /export-pdf | ✅ Download Button | ✅ Complete |
| Word Export | ✅ POST /export-word | ✅ Download Button | ✅ Complete |
| Validation | ✅ Pydantic | ✅ Client-side | ✅ Complete |
| Error Handling | ✅ Exceptions | ✅ Messages | ✅ Complete |

---

## 🚀 TYPICAL WORKFLOW

```
1. START
   ↓
2. Read QUICKSTART.md (5 min)
   ↓
3. Run Backend (terminal 1)
   ↓
4. Run Frontend (terminal 2)
   ↓
5. Upload Sample Questions
   ↓
6. Check Dashboard
   ↓
7. Generate First Paper
   ↓
8. Download PDF or Word
   ↓
9. ✅ SUCCESS!
```

---

## 💡 COMMON TASKS

### "How do I upload questions?"
1. Go to **Upload Questions** page
2. Choose JSON or CSV format
3. Paste/upload content
4. Click **Upload Questions**
→ Read: [README.md](README.md) → "Using the Application" → Step 1

### "How do I generate a paper?"
1. Go to **Generate Question Paper** page
2. Enter subject name
3. Customize if needed (college, exam, time)
4. Click **Generate Paper**
→ Read: [QUICKSTART.md](QUICKSTART.md) → "3. Generate Your First Paper"

### "How do I download the paper?"
1. After generation, click **PDF** or **Word** button
2. File downloads automatically
3. Open with your application
→ Read: [README.md](README.md) → "Using the Application" → Step 3

### "How do I check question stats?"
1. Go to **Dashboard** page
2. See totals, distribution, units
3. Filter by subject if needed
→ Read: [README.md](README.md) → "Using the Application" → Step 2

---

## 🔧 CUSTOMIZATION GUIDE

### Change Backend Port
Edit `backend/app/main.py` at the bottom:
```python
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)  # Change 8000 to 8001
```

### Change Frontend Port
Edit `frontend/vite.config.js`:
```javascript
server: {
    port: 3001,  // Change 3000 to 3001
    ...
}
```

### Change Question Paper Template
Edit `backend/app/services/export_service.py`:
- Line 15-160: HTML template
- Line 185-280: Word document generation

### Change Database
Edit `backend/app/database.py`:
```python
DATABASE_URL = "sqlite:///./question_bank.db"  # Change to PostgreSQL URL
```

---

## 📞 NEED HELP?

### Error or Issue?
1. Check [QUICKSTART.md](QUICKSTART.md) → "Common Issues"
2. Check [README.md](README.md) → "Troubleshooting"
3. Review API docs at http://localhost:8000/docs
4. Check code comments in relevant file

### Want to Understand Something?
1. Check [README.md](README.md) → appropriate section
2. Check [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) → details
3. Look at code comments in implementation file
4. Check API examples in [README.md](README.md)

### Want to Modify Something?
1. Understand current implementation (read code)
2. Check [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for context
3. Make changes
4. Test thoroughly
5. Update documentation if needed

---

## ✅ VERIFICATION CHECKLIST

Before you start, verify:
- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 16+ installed (`node --version`)
- [ ] Port 8000 available
- [ ] Port 3000 available
- [ ] Read QUICKSTART.md
- [ ] Have 20+ free MB disk space

---

## 🎉 YOU'RE READY!

Everything is set up and ready to use. Pick your starting point:

1. **Want to run it?** → [QUICKSTART.md](QUICKSTART.md)
2. **Want to understand it?** → [README.md](README.md)
3. **Want technical details?** → [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
4. **Want an overview?** → [DELIVERY_SUMMARY.md](DELIVERY_SUMMARY.md)

---

## 📝 FILE MANIFEST

| File | Purpose | Read Time |
|------|---------|-----------|
| [QUICKSTART.md](QUICKSTART.md) | Fast setup guide | 5 min |
| [README.md](README.md) | Complete manual | 30 min |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Technical details | 15 min |
| [DELIVERY_SUMMARY.md](DELIVERY_SUMMARY.md) | Project overview | 10 min |
| [sample_questions.json](sample_questions.json) | Sample data | 2 min |

---

## 🏁 NEXT STEP

**Choose your path above and get started!**

The system is complete, tested, and ready to use. 

**Happy generating! 🎓**

---

*Question Paper Generator v1.0.0*  
*All documentation linked from this page*  
*Start with QUICKSTART.md for fastest setup*
