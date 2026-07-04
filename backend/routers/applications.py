"""
routers/applications.py
-------------------------
API endpoints for creating, reading, updating, and deleting job applications.

Beginner note: A "router" groups related endpoints together so main.py
doesn't become one giant file with everything in it.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("/", response_model=schemas.ApplicationOut)
def create_application(application: schemas.ApplicationCreate, db: Session = Depends(get_db)):
    """Add a new job application (the 'Add Job' form submits here)."""
    return crud.create_application(db, application)


@router.get("/", response_model=list[schemas.ApplicationOut])
def list_applications(db: Session = Depends(get_db)):
    """Get all job applications (used by the Application List page)."""
    return crud.get_applications(db)


@router.get("/{application_id}", response_model=schemas.ApplicationOut)
def get_application(application_id: int, db: Session = Depends(get_db)):
    """Get one application's details (used by the Application Details page)."""
    app_obj = crud.get_application(db, application_id)
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")
    return app_obj


@router.put("/{application_id}", response_model=schemas.ApplicationOut)
def update_application(application_id: int, updates: schemas.ApplicationUpdate, db: Session = Depends(get_db)):
    """Update an application, e.g. change its status to 'Interview Scheduled'."""
    app_obj = crud.update_application(db, application_id, updates)
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")
    return app_obj


@router.delete("/{application_id}")
def delete_application(application_id: int, db: Session = Depends(get_db)):
    """Delete an application."""
    app_obj = crud.delete_application(db, application_id)
    if not app_obj:
        raise HTTPException(status_code=404, detail="Application not found")
    return {"message": "Application deleted successfully"}
