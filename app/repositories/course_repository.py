from app.models.course import Course
from app.repositories.base import Repository
from app.schemas.course import CourseCreate, CourseUpdate


class CourseRepository(Repository[Course, CourseCreate, CourseUpdate]):
    pass


course_repository = CourseRepository(Course)
