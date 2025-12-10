from typing import Generator  # Import Generator type hint

from app.db.session import SessionLocal  # Import SessionLocal to create DB sessions


def get_db() -> Generator:  # Dependency to get a database session
    try:
        db = SessionLocal()  # Create a new database session
        yield db  # Yield the session to the path operation
    finally:
        db.close()  # Close the session after the request is done
