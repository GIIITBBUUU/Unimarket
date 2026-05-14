from sqlalchemy.orm import Session
from src.models.user import User
from typing import Optional, List


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    return db.query(User).filter(User.username == username).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    return db.query(User).offset(skip).limit(limit).all()


def get_active_users(db: Session, limit: int = 100) -> List[User]:
    return db.query(User).filter(User.is_active == True).limit(limit).all()


def get_admin_users(db: Session) -> List[User]:
    return db.query(User).filter(User.is_admin == True).all()


def search_users(db: Session, query: str, limit: int = 20) -> List[User]:
    pattern = f"%{query}%"
    return (
        db.query(User)
        .filter((User.username.ilike(pattern)) | (User.email.ilike(pattern)))
        .limit(limit)
        .all()
    )


def count_users(db: Session) -> int:
    return db.query(User).count()


def create_user(
    db: Session, email: str, username: str, password_hash: str
) -> User:
    db_user = User(email=email, username=username, password_hash=password_hash)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, **kwargs) -> Optional[User]:
    user = get_user_by_id(db, user_id)
    if not user:
        return None
    for key, value in kwargs.items():
        if hasattr(user, key):
            setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user


def deactivate_user(db: Session, user_id: int) -> Optional[User]:
    user = get_user_by_id(db, user_id)
    if not user:
        return None
    user.is_active = False
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> bool:
    user = get_user_by_id(db, user_id)
    if not user:
        return False
    db.delete(user)
    db.commit()
    return True
