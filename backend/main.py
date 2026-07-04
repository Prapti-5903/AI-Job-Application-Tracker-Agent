"""
main.py
--------
This is the ENTRY POINT of our backend. Running this file starts the
FastAPI server.

To run:  uvicorn main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
import models  # noqa: F401  (imported so SQLAlchemy knows about the tables below)
from routers import applications, ai, dashboard

# This line creates all database tables (if they don't already exist)
# based on the models defined in models.py.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Job Application Tracker Agent",
    description="A resume-worthy Agentic AI project that tracks job applications "
    "and uses an AI agent (LangGraph) to analyze job descriptions, "
    "generate cover letters, follow-up emails, and interview prep.",
    version="1.0.0",
)

# CORS lets our React frontend (running on a different port) talk to this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for a learning project, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all our route groups
app.include_router(applications.router)
app.include_router(ai.router)
app.include_router(dashboard.router)


@app.get("/")
def root():
    """Simple health-check endpoint."""
    return {"message": "AI Job Application Tracker Agent API is running 🚀"}
