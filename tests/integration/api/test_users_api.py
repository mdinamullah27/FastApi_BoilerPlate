from faker import Faker
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.config import settings
from app.repositories.user_repository import user_repository

fake = Faker()


def test_get_users_superuser_me(
    client: TestClient, superuser_token_headers: dict[str, str]
):
    r = client.get(f"{settings.API_V1_STR}/users/me", headers=superuser_token_headers)
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["is_superuser"] is True
    assert current_user["email"] == settings.FIRST_SUPERUSER


def test_create_user_new_user(
    client: TestClient, superuser_token_headers: dict[str, str], session: Session
):
    username = fake.email()
    password = fake.password()
    data = {"email": username, "password": password}
    r = client.post(
        f"{settings.API_V1_STR}/users/",
        headers=superuser_token_headers,
        json=data,
    )
    assert 200 <= r.status_code < 300
    created_user = r.json()
    user = user_repository.get_by_email(session, email=username)
    assert user
    assert user.email == created_user["email"]
