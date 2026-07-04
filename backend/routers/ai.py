"""
routers/ai.py
--------------
API endpoints that trigger the AI AGENT.

These endpoints are the bridge between the frontend and our LangGraph
agent (agent/graph.py). They:
  1. Load the application from the database
  2. Run the agent (or part of it)
  3. Save the AI outputs into the ai_reports table
  4. Return the results to the frontend
"""

from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db
from agent.graph import run_full_analysis, _ask
from agent import prompts

router = APIRouter(tags=["AI Agent"])


def _days_since(date_applied_str: str) -> int:
    """Small helper to calculate how many days ago the user applied."""
    try:
        applied_date = datetime.strptime(date_applied_str, "%Y-%m-%d").date()
        return max((date.today() - applied_date).days, 0)
    except ValueError:
        return 0


@router.post("/analyze", response_model=schemas.AIReportOut)
def analyze_application(request: schemas.AnalyzeRequest, db: Session = Depends(get_db)):
    """
    Runs the FULL agent workflow for one application:
    summarize -> extract skills -> compare -> cover letter -> follow-up
    -> next action -> interview checklist. Saves everything to the DB.
    """
    app_obj = crud.get_application(db, request.application_id)
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")

    user_skills = [s.skill_name for s in crud.get_user_skills(db)]
    days = _days_since(app_obj.date_applied)

    result = run_full_analysis(
        company_name=app_obj.company_name,
        job_title=app_obj.job_title,
        job_description=app_obj.job_description,
        status=app_obj.status,
        days_since_applied=days,
        user_skills=user_skills,
    )

    # Convert lists to comma-separated strings so they fit in simple Text columns
    report_data = {
        "summary": result["summary"],
        "extracted_skills": ", ".join(result["required_skills"]),
        "missing_skills": ", ".join(result["missing_skills"]),
        "cover_letter": result["cover_letter"],
        "follow_up_email": result["follow_up_email"],
        "next_action": result["next_action"],
        "interview_checklist": ", ".join(result["interview_checklist"]),
    }

    return crud.save_ai_report(db, request.application_id, report_data)


@router.post("/cover-letter")
def generate_cover_letter_only(request: schemas.CoverLetterRequest, db: Session = Depends(get_db)):
    """Regenerates JUST the cover letter (e.g. user wants a different tone)."""
    app_obj = crud.get_application(db, request.application_id)
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")

    user_skills = [s.skill_name for s in crud.get_user_skills(db)]

    prompt = prompts.COVER_LETTER_PROMPT.format(
        tone=request.tone,
        user_skills=", ".join(user_skills) or "their current skills",
        required_skills="the job's required skills",
        company_name=app_obj.company_name,
        job_title=app_obj.job_title,
        job_description=app_obj.job_description,
    )
    cover_letter = _ask(prompt)
    crud.save_ai_report(db, request.application_id, {"cover_letter": cover_letter})
    return {"cover_letter": cover_letter}


@router.post("/follow-up")
def generate_follow_up_only(request: schemas.FollowUpRequest, db: Session = Depends(get_db)):
    """Regenerates JUST the follow-up email."""
    app_obj = crud.get_application(db, request.application_id)
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")

    days = request.days_since_applied
    if days is None:
        days = _days_since(app_obj.date_applied)

    prompt = prompts.FOLLOW_UP_EMAIL_PROMPT.format(
        days_since_applied=days,
        job_title=app_obj.job_title,
        company_name=app_obj.company_name,
    )
    follow_up_email = _ask(prompt)
    crud.save_ai_report(db, request.application_id, {"follow_up_email": follow_up_email})
    return {"follow_up_email": follow_up_email}


@router.get("/ai-report/{application_id}", response_model=schemas.AIReportOut)
def get_ai_report(application_id: int, db: Session = Depends(get_db)):
    """Fetch the saved AI report for an application (used by AI Analysis page)."""
    report = crud.get_ai_report(db, application_id)
    if not report:
        raise HTTPException(status_code=404, detail="No AI report found. Run /analyze first.")
    return report
