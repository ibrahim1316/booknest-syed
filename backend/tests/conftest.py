import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.database import get_db
from app.models.base import Base
from app.models import User, Author, Category, Book, BorrowRecord
from app.core.config import settings
from app.core.security import hash_password, create_access_token
from app.core.cache import catalog_cache


test_engine = create_engine(settings.TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture()
def db_session():

    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(autouse=True)
def clear_cache():
    catalog_cache.clear()
    yield
    catalog_cache.clear()


@pytest.fixture()
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()


@pytest.fixture()
def member_user(db_session):

    user = User(
        name="Test Member",
        email="member@test.com",
        password_hash=hash_password("Member@123"),
        role="member"
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


@pytest.fixture()
def librarian_user(db_session):

    user = User(
        name="Test Librarian",
        email="librarian@test.com",
        password_hash=hash_password("Librarian@123"),
        role="librarian"
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


@pytest.fixture()
def member_headers(member_user):

    token = create_access_token(
        user_id=member_user.id,
        role=member_user.role
    )

    return {
        "Authorization": f"Bearer {token}"
    }


@pytest.fixture()
def librarian_headers(librarian_user):

    token = create_access_token(
        user_id=librarian_user.id,
        role=librarian_user.role
    )

    return {
        "Authorization": f"Bearer {token}"
    }


@pytest.fixture()
def author(db_session):

    author = Author(
        name="Test Author",
        bio="Test author biography"
    )

    db_session.add(author)
    db_session.commit()
    db_session.refresh(author)

    return author


@pytest.fixture()
def category(db_session):

    category = Category(name="Test Category")

    db_session.add(category)
    db_session.commit()
    db_session.refresh(category)

    return category


@pytest.fixture()
def book_payload(author, category):

    return {
        "isbn": "0000000019",
        "title": "Test Book",
        "author_id": author.id,
        "category_id": category.id,
        "total_copies": 5,
        "published_year": 2025
    }


@pytest.fixture()
def created_book(client, librarian_headers, book_payload):

    response = client.post(
        "/books/",
        json=book_payload,
        headers=librarian_headers
    )

    assert response.status_code == 201

    return response.json()