from typing import Optional
from pydantic import BaseModel

from app.schemas.user import User

# Shared properties
class CourseBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    submitter_id: Optional[int] = None

# Properties to receive via API on creation
class CourseCreate(CourseBase):
    title: str
    
# Properties to receive via API on update
class CourseUpdate(CourseBase):
    pass

class CourseInDBBase(CourseBase):
    id: int
    title: str
    submitter: User

    class Config:
        from_attributes = True

# Additional properties to return via API
class Course(CourseInDBBase):
    pass
