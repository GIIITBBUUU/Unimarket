from src.database import SessionLocal
from src.models import User, Category


def seed():
    db = SessionLocal()
    try:
        if db.query(User).count() == 0:
            users = [
                User(
                    email="admin@unimarket.com",
                    username="admin",
                    password_hash="hashed_adminpassword",
                    is_admin=True,
                ),
                User(
                    email="user1@unimarket.com",
                    username="user1",
                    password_hash="hashed_userpassword1",
                ),
                User(
                    email="user2@unimarket.com",
                    username="user2",
                    password_hash="hashed_userpassword2",
                ),
            ]
            db.add_all(users)
            db.commit()
            print(f"Created {len(users)} users")

        if db.query(Category).count() == 0:
            categories = [
                Category(name="Books", description="Учебники и книги", slug="books"),
                Category(
                    name="Electronics",
                    description="Электроника и гаджеты",
                    slug="electronics",
                ),
                Category(
                    name="Furniture",
                    description="Мебель и предметы интерьера",
                    slug="furniture",
                ),
            ]
            db.add_all(categories)
            db.commit()
            print(f"Created {len(categories)} categories")

        print("Seeding complete!")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed()
