from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.utils.settings import settings

# Parent class for all database models (tables).
Base = declarative_base()

# Connects SQLAlchemy to PostgreSQL using the URL from .env.
engine = create_engine(url=settings.DB_CONNECTION)

# Creates new database sessions when called.
LocalSession = sessionmaker(bind=engine)


# Opens a DB session for each request and closes it when done.
def get_db():
    session = LocalSession()
    try:
        yield session

    finally:
        session.close()