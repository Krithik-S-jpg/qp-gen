"""
Main FastAPI application for Question Paper Generator
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db
from app.routes import questions_router, papers_router

# Initialize FastAPI app
app = FastAPI(
    title="Question Paper Generator",
    description="Automated Question Paper Generation System",
    version="1.0.0"
)

# Add CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
init_db()

# Include routers
app.include_router(questions_router)
app.include_router(papers_router)


@app.get("/")
def read_root():
    """
    Root endpoint - returns API information
    """
    return {
        "message": "Welcome to Question Paper Generator API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "questions": "/api/questions",
            "papers": "/api/papers"
        }
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "Question Paper Generator"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
