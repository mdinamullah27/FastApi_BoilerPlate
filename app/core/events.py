from typing import Callable  # Import Callable type for type hinting
from fastapi import FastAPI  # Import FastAPI class
from sqlalchemy import inspect  # Import inspect to check for existing tables
from app.core.logging import setup_logging  # Import logging setup function
# Import database components for table creation
from app.db.session import engine  # Import database engine
from app.db.base import Base  # Import Base class which contains all models

def create_start_app_handler(app: FastAPI) -> Callable:  # Function to create startup handler
    async def start_app() -> None:  # Async function that runs on startup
        setup_logging()  # Initialize logging configuration
        
        # Check if tables already exist to avoid repetitive logs
        inspector = inspect(engine)
        existing_tables = inspector.get_table_names()
        
        # Get list of model tables defined in our app
        model_tables = [table.name for table in Base.metadata.sorted_tables]
        
        # Check if all model tables exist in the database
        if all(table in existing_tables for table in model_tables):
            print("✅ Database tables already exist.")
        else:
            # Create all database tables automatically on startup
            # This reads all models imported in db/base.py and creates their tables
            Base.metadata.create_all(bind=engine)  # Create tables in database
            print("✅ Database tables created successfully!")  # Print success message
            
        # Add other startup tasks here (e.g., db connection check, redis pool)
    return start_app  # Return the startup function

def create_stop_app_handler(app: FastAPI) -> Callable:  # Function to create shutdown handler
    async def stop_app() -> None:  # Async function that runs on shutdown
        # Add shutdown tasks here (e.g., close db connection)
        pass  # Do nothing for now
    return stop_app  # Return the shutdown function
