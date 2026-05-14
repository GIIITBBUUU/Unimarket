import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.database import Base
from src.crud import user as crud_user


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    TestSession = sessionmaker(bind=engine)
    session = TestSession()
    yield session
    session.close()
    Base.metadata.drop_all(bind=engine)


def test_create_user(db_session):
    user = crud_user.create_user(
        db_session,
        email="test@example.com",
        username="testuser",
        password_hash="hash123",
    )
    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.username == "testuser"
    assert user.is_active is True
    assert user.is_admin is False


def test_get_user_by_id(db_session):
    user = crud_user.create_user(
        db_session,
        email="test@example.com",
        username="testuser",
        password_hash="hash123",
    )
    found = crud_user.get_user_by_id(db_session, user.id)
    assert found is not None
    assert found.id == user.id


def test_get_user_by_email(db_session):
    crud_user.create_user(
        db_session,
        email="unique@example.com",
        username="unique",
        password_hash="hash123",
    )
    found = crud_user.get_user_by_email(db_session, "unique@example.com")
    assert found is not None
    assert found.email == "unique@example.com"


def test_get_nonexistent_user(db_session):
    user = crud_user.get_user_by_id(db_session, 999)
    assert user is None


def test_update_user(db_session):
    user = crud_user.create_user(
        db_session,
        email="old@example.com",
        username="oldname",
        password_hash="hash123",
    )
    updated = crud_user.update_user(
        db_session, user.id, username="newname", email="new@example.com"
    )
    assert updated.username == "newname"
    assert updated.email == "new@example.com"


def test_delete_user(db_session):
    user = crud_user.create_user(
        db_session,
        email="delete@example.com",
        username="deleteme",
        password_hash="hash123",
    )
    success = crud_user.delete_user(db_session, user.id)
    assert success is True
    deleted = crud_user.get_user_by_id(db_session, user.id)
    assert deleted is None


def test_count_users(db_session):
    for i in range(3):
        crud_user.create_user(
            db_session,
            email=f"user{i}@example.com",
            username=f"user{i}",
            password_hash="hash123",
        )
    count = crud_user.count_users(db_session)
    assert count == 3


def test_search_users(db_session):
    crud_user.create_user(
        db_session,
        email="alice@example.com",
        username="alice",
        password_hash="hash123",
    )
    crud_user.create_user(
        db_session,
        email="bob@example.com",
        username="bob",
        password_hash="hash123",
    )
    results = crud_user.search_users(db_session, query="alice")
    assert len(results) == 1
    assert results[0].username == "alice"


def test_deactivate_user(db_session):
    user = crud_user.create_user(
        db_session,
        email="active@example.com",
        username="activeuser",
        password_hash="hash123",
    )
    assert user.is_active is True
    deactivated = crud_user.deactivate_user(db_session, user.id)
    assert deactivated.is_active is False
