from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models.user import User
from app.repositories.user_repository import user_repository
from app.schemas.user import UserCreate


class UserService:
    def create_user(self, db: Session, user_in: UserCreate) -> User:
        db_user = user_repository.get_by_email(db, email=user_in.email)
        if db_user:
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )
        hashed_password = get_password_hash(user_in.password)
        user_in.password = hashed_password
        user = user_repository.create(db, obj_in=user_in)
        return user


user_service = UserService()
