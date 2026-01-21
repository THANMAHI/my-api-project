# src/database.py
from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
import os

# 1. Load environment variables from .env file
load_dotenv()

# 2. Get the DB URL from environment, or use sqlite as a fallback for safety
DATABASE_URL = os.getenv("DATABASE_URL")

# 3. Create the database engine
# echo=True prints SQL queries to the console (good for debugging)
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    """
    Creates the database tables based on the SQLModel models.
    """
    SQLModel.metadata.create_all(engine)

def get_session():
    """
    Dependency function to provide a database session to FastAPI endpoints.
    """
    with Session(engine) as session:
        yield session