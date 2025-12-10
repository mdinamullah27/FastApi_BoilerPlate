from sqlalchemy.orm import Session

from app.models.course import Course
from app.repositories.course_repository import course_repository
from app.schemas.course import CourseCreate


class CourseService:
    def create_course(self, db: Session, course_in: CourseCreate) -> Course:
        course = course_repository.create(db, obj_in=course_in)
        return course


course_service = CourseService()
