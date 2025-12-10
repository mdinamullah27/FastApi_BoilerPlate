from faker import Faker
from sqlalchemy.orm import Session

from app.schemas.user import UserCreate
from app.services.user_service import user_service

fake = Faker()


def test_create_user(session: Session):
    email = fake.email()
    password = fake.password()
    user_in = UserCreate(email=email, password=password)
    user = user_service.create_user(session, user_in=user_in)
    assert user.email == email
    assert hasattr(user, "hashed_password")
