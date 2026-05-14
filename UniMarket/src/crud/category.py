from sqlalchemy.orm import Session
from src.models.category import Category
from typing import Optional, List


def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
    return db.query(Category).filter(Category.id == category_id).first()


def get_category_by_name(db: Session, name: str) -> Optional[Category]:
    return db.query(Category).filter(Category.name == name).first()


def get_categories(db: Session, skip: int = 0, limit: int = 100) -> List[Category]:
    return db.query(Category).offset(skip).limit(limit).all()


def count_categories(db: Session) -> int:
    return db.query(Category).count()


def create_category(
    db: Session, name: str, description: Optional[str] = None, slug: Optional[str] = None
) -> Category:
    db_category = Category(name=name, description=description, slug=slug)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def update_category(db: Session, category_id: int, **kwargs) -> Optional[Category]:
    category = get_category_by_id(db, category_id)
    if not category:
        return None
    for key, value in kwargs.items():
        if hasattr(category, key):
            setattr(category, key, value)
    db.commit()
    db.refresh(category)
    return category


def delete_category(db: Session, category_id: int) -> bool:
    category = get_category_by_id(db, category_id)
    if not category:
        return False
    db.delete(category)
    db.commit()
    return True
