from sqlalchemy import create_engine  # Import create_engine to connect to DB
from sqlalchemy.orm import sessionmaker  # Import sessionmaker to create DB sessions

from app.core.config import settings  # Import settings to get database URL

# Create the database engine using the URL from settings
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
# Create a SessionLocal class for creating database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
