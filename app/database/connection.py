
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings


# SQLite needs this setting for FastAPI's request handling.
connect_args = {}

if settings.DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}


# Create database engine.
engine = create_engine(
    settings.DATABASE_URL,
    connect_args=connect_args,
)


# Create database session factory.
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)


# Base class for all database models.
class Base(DeclarativeBase):
    pass


# Database dependency for API endpoints.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
