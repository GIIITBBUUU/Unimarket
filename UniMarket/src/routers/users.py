from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.database import get_db
from src.crud import user as crud_user
from src.schemas import UserCreate, UserUpdate, UserResponse, UserListResponse
from src.dependencies import get_current_user, get_current_active_admin
from src.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=UserListResponse)
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    if limit > 100:
        limit = 100
    users = crud_user.get_users(db, skip=skip, limit=limit)
    total = crud_user.count_users(db)
    return UserListResponse(users=users, total=total, skip=skip, limit=limit)


@router.get("/search", response_model=List[UserResponse])
def search_users(q: str, limit: int = 20, db: Session = Depends(get_db)):
    if len(q) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Search query must be at least 2 characters",
        )
    return crud_user.search_users(db, query=q, limit=limit)


@router.get("/me", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserResponse)
def update_my_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    update_data = user_update.model_dump(exclude_unset=True)
    update_data.pop("is_admin", None)
    update_data.pop("is_active", None)
    updated = crud_user.update_user(db, current_user.id, **update_data)
    return updated


@router.get("/admin/stats")
def get_admin_stats(
    admin_user: User = Depends(get_current_active_admin),
    db: Session = Depends(get_db),
):
    total_users = crud_user.count_users(db)
    active_users = len(crud_user.get_active_users(db))
    admin_users = len(crud_user.get_admin_users(db))
    return {
        "admin": admin_user.username,
        "total_users": total_users,
        "active_users": active_users,
        "admin_users": admin_users,
    }


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    return user


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    if crud_user.get_user_by_email(db, email=user_in.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    if crud_user.get_user_by_username(db, username=user_in.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken",
        )
    password_hash = f"hashed_{user_in.password}"
    return crud_user.create_user(
        db,
        email=user_in.email,
        username=user_in.username,
        password_hash=password_hash,
    )


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    update_data = user_in.model_dump(exclude_unset=True)
    if "email" in update_data:
        existing = crud_user.get_user_by_email(db, email=update_data["email"])
        if existing and existing.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )
    if "username" in update_data:
        existing = crud_user.get_user_by_username(db, username=update_data["username"])
        if existing and existing.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken",
            )
    return crud_user.update_user(db, user_id=user_id, **update_data)


@router.post("/{user_id}/deactivate", response_model=UserResponse)
def deactivate_user(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.deactivate_user(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found",
        )
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    success = crud_user.delete_user(db, user_id=user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found",
        )
    return None
