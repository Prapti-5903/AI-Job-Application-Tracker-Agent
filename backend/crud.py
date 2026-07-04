"""
crud.py
--------
CRUD = Create, Read, Update, Delete.

This file contains simple reusable functions that talk directly to the
database. Keeping them here (instead of inside routers) keeps our route
files clean and focused on "handling the request", not "database logic".
"""

from sqlalchemy.orm import Session
import models
import schemas


# ---------- Application CRUD ----------

def create_application(db: Session, application: schemas.ApplicationCreate):
    db_app = models.Application(**application.dict())
    db.add(db_app)
    db.commit()
    db.refresh(db_app)  # refresh to get the auto-generated id
    return db_app


def get_applications(db: Session):
    return db.query(models.Application).order_by(models.Application.id.desc()).all()


def get_application(db: Session, application_id: int):
    return db.query(models.Application).filter(models.Application.id == application_id).first()


def update_application(db: Session, application_id: int, updates: schemas.ApplicationUpdate):
    db_app = get_application(db, application_id)
    if not db_app:
        return None
    # Only update fields that were actually provided (not None)
    for field, value in updates.dict(exclude_unset=True).items():
        setattr(db_app, field, value)
    db.commit()
    db.refresh(db_app)
    return db_app


def delete_application(db: Session, application_id: int):
    db_app = get_application(db, application_id)
    if not db_app:
        return None
    db.delete(db_app)
    db.commit()
    return db_app


# ---------- AI Report CRUD ----------

def get_ai_report(db: Session, application_id: int):
    return db.query(models.AIReport).filter(models.AIReport.application_id == application_id).first()


def save_ai_report(db: Session, application_id: int, data: dict):
    """
    Creates a new AI report if one doesn't exist yet for this application,
    otherwise updates the existing one. This keeps a 1-to-1 relationship.
    """
    report = get_ai_report(db, application_id)
    if report is None:
        report = models.AIReport(application_id=application_id, **data)
        db.add(report)
    else:
        for field, value in data.items():
            setattr(report, field, value)
    db.commit()
    db.refresh(report)
    return report


# ---------- User Skill CRUD ----------

def get_user_skills(db: Session):
    return db.query(models.UserSkill).all()


def add_user_skill(db: Session, skill: schemas.UserSkillCreate):
    existing = db.query(models.UserSkill).filter(models.UserSkill.skill_name == skill.skill_name).first()
    if existing:
        return existing
    db_skill = models.UserSkill(skill_name=skill.skill_name)
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill


def delete_user_skill(db: Session, skill_id: int):
    skill = db.query(models.UserSkill).filter(models.UserSkill.id == skill_id).first()
    if skill:
        db.delete(skill)
        db.commit()
    return skill


# ---------- Dashboard stats ----------

def get_dashboard_stats(db: Session):
    apps = db.query(models.Application).all()
    return {
        "total_applications": len(apps),
        "applied": len([a for a in apps if a.status == "Applied"]),
        "interview_scheduled": len([a for a in apps if a.status == "Interview Scheduled"]),
        "rejected": len([a for a in apps if a.status == "Rejected"]),
        "offer_received": len([a for a in apps if a.status == "Offer Received"]),
    }
