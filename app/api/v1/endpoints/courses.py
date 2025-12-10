from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.api.deps import auth
from app.api.deps.database import get_db
from app.repositories.course_repository import course_repository
from app.services.course_service import course_service

router = APIRouter()


@router.get("/", response_model=List[schemas.Course])
def read_courses(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve courses.
    """
    courses = course_repository.get_multi(db, skip=skip, limit=limit)
    return courses


@router.post("/", response_model=schemas.Course)
def create_course(
    *,
    db: Session = Depends(get_db),
    course_in: schemas.CourseCreate,
    current_user: models.User = Depends(auth.get_current_active_user),
) -> Any:
    """
    Create new course.
    """
    course_in.submitter_id = current_user.id
    course = course_service.create_course(db, course_in=course_in)
    return course


@router.get("/{course_id}", response_model=schemas.Course)
def read_course_by_id(
    course_id: int,
    db: Session = Depends(get_db),
) -> Any:
    """
    Get a specific course by id.
    """
    course = course_repository.get(db, id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course
