"""
models.py
----------
This file defines our database TABLES using SQLAlchemy ORM classes.

Beginner note: Each class below becomes one table in the database.
Each attribute (e.g. company_name) becomes one column in that table.

We have 3 tables:
1. Application   -> stores each job application the user adds
2. AIReport       -> stores the AI-generated outputs for each application
3. UserSkill      -> stores the skills the user already has
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Application(Base):
    """One row = one job application the user is tracking."""

    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    job_title = Column(String, nullable=False)
    job_link = Column(String, nullable=True)
    location = Column(String, nullable=True)
    salary = Column(String, nullable=True)  # optional, kept as text (e.g. "12 LPA")
    job_description = Column(Text, nullable=False)
    date_applied = Column(String, nullable=False)  # stored as "YYYY-MM-DD" string, simple for beginners
    status = Column(String, default="Applied")  # Applied / Interview Scheduled / Rejected / Offer Received
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # One application can have one AI report (1-to-1 relationship)
    ai_report = relationship(
        "AIReport", back_populates="application", uselist=False, cascade="all, delete"
    )


class AIReport(Base):
    """Stores everything the AI agent generates for a given application."""

    __tablename__ = "ai_reports"

    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"))

    summary = Column(Text, nullable=True)                  # short summary of the JD
    extracted_skills = Column(Text, nullable=True)         # JSON string list of required skills
    missing_skills = Column(Text, nullable=True)           # JSON string list of skills user lacks
    cover_letter = Column(Text, nullable=True)              # generated cover letter
    follow_up_email = Column(Text, nullable=True)           # generated follow-up email
    next_action = Column(Text, nullable=True)               # e.g. "Wait 5 days before following up"
    interview_checklist = Column(Text, nullable=True)       # JSON string list of prep items
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    application = relationship("Application", back_populates="ai_report")


class UserSkill(Base):
    """Stores the skills the user currently has, used for skill-gap comparison."""

    __tablename__ = "user_skills"

    id = Column(Integer, primary_key=True, index=True)
    skill_name = Column(String, nullable=False, unique=True)
