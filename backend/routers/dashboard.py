"""
routers/dashboard.py
----------------------
Endpoints for the Dashboard page (application counts) and
for managing the user's own skill list (used for skill-gap comparison).
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(tags=["Dashboard & Skills"])


@router.get("/dashboard", response_model=schemas.DashboardStats)
def dashboard_stats(db: Session = Depends(get_db)):
    """Returns counts for Total / Applied / Interview / Rejected / Offer."""
    return crud.get_dashboard_stats(db)


@router.get("/skills", response_model=list[schemas.UserSkillOut])
def list_skills(db: Session = Depends(get_db)):
    """Get the user's saved skills (Settings page)."""
    return crud.get_user_skills(db)


@router.post("/skills", response_model=schemas.UserSkillOut)
def add_skill(skill: schemas.UserSkillCreate, db: Session = Depends(get_db)):
    """Add a new skill to the user's profile."""
    return crud.add_user_skill(db, skill)


@router.delete("/skills/{skill_id}")
def delete_skill(skill_id: int, db: Session = Depends(get_db)):
    """Remove a skill from the user's profile."""
    skill = crud.delete_user_skill(db, skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    return {"message": "Skill deleted successfully"}
