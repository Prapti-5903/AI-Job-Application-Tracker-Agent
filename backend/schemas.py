"""
schemas.py
-----------
This file defines Pydantic "schemas" (data shapes) used to:
1. Validate incoming data from the frontend (requests).
2. Shape outgoing data sent back to the frontend (responses).

Beginner note: models.py = database tables.
              schemas.py = "the shape of JSON data" sent/received over the API.
They look similar but serve different purposes.
"""

from pydantic import BaseModel
from typing import Optional, List


# ---------- Application schemas ----------

class ApplicationBase(BaseModel):
    company_name: str
    job_title: str
    job_link: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[str] = None
    job_description: str
    date_applied: str
    status: Optional[str] = "Applied"
    notes: Optional[str] = None


class ApplicationCreate(ApplicationBase):
    """Used when the user submits the 'Add Job' form."""
    pass


class ApplicationUpdate(BaseModel):
    """Used when updating an application (e.g. changing status). All fields optional."""
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    job_link: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[str] = None
    job_description: Optional[str] = None
    date_applied: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None


class ApplicationOut(ApplicationBase):
    id: int

    class Config:
        from_attributes = True  # allows converting SQLAlchemy objects -> Pydantic automatically


# ---------- AI Report schemas ----------

class AIReportOut(BaseModel):
    id: int
    application_id: int
    summary: Optional[str] = None
    extracted_skills: Optional[str] = None
    missing_skills: Optional[str] = None
    cover_letter: Optional[str] = None
    follow_up_email: Optional[str] = None
    next_action: Optional[str] = None
    interview_checklist: Optional[str] = None

    class Config:
        from_attributes = True


class AnalyzeRequest(BaseModel):
    """Body for POST /analyze - run the full AI agent workflow on an application."""
    application_id: int


class CoverLetterRequest(BaseModel):
    """Body for POST /cover-letter - regenerate just the cover letter."""
    application_id: int
    tone: Optional[str] = "professional"  # e.g. professional / friendly / confident


class FollowUpRequest(BaseModel):
    """Body for POST /follow-up - regenerate just the follow-up email."""
    application_id: int
    days_since_applied: Optional[int] = None


# ---------- User Skill schemas ----------

class UserSkillCreate(BaseModel):
    skill_name: str


class UserSkillOut(BaseModel):
    id: int
    skill_name: str

    class Config:
        from_attributes = True


# ---------- Dashboard schema ----------

class DashboardStats(BaseModel):
    total_applications: int
    applied: int
    interview_scheduled: int
    rejected: int
    offer_received: int
