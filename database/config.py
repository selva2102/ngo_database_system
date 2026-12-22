import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from .models import Base

load_dotenv(encoding='utf-8-sig')

database_url = os.getenv("DATABASE_URL", "sqlite:///./ngo_database.db")  # Default to SQLite for testing

try:
    # For MySQL, create database if it doesn't exist
    if database_url.startswith("mysql"):
        # Connect to MySQL server without specifying database
        server_url = database_url.rsplit('/', 1)[0]  # Remove /ngo_db
        server_engine = create_engine(server_url, echo=True)
        with server_engine.connect() as conn:
            conn.execute(text("CREATE DATABASE IF NOT EXISTS ngo_db"))
            conn.commit()

    engine = create_engine(database_url, echo=True)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("Database and tables created successfully")
except Exception as e:
    print(f"Database connection error: {e}")
    print("Falling back to SQLite...")
    database_url = "sqlite:///./ngo_database.db"
    engine = create_engine(database_url, echo=True)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
