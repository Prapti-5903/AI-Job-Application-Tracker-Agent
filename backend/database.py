"""
database.py
------------
This file sets up the connection to our SQLite database using SQLAlchemy.

Beginner note: Think of this file as the "bridge" between our Python code
and the actual database file (job_tracker.db) that will be created on disk.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# The database URL. "sqlite:///./job_tracker.db" means:
# - use SQLite
# - store the file as job_tracker.db in the current folder
SQLALCHEMY_DATABASE_URL = "sqlite:///./job_tracker.db"

# The "engine" is the actual connection to the database.
# connect_args is only needed for SQLite to allow usage across threads
# (FastAPI can handle multiple requests at once).
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal is a factory that creates new database "sessions".
# A session is like a temporary workspace to talk to the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class that all our database models (tables) will inherit from.
Base = declarative_base()


def get_db():
    """
    This function is used by FastAPI as a "dependency".
    It creates a new database session for each request,
    gives it to the endpoint function to use, and then
    closes it afterwards (even if there was an error).
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
