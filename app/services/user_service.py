# app/services/user_service.py
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.auth.auth import hash_password, verify_password, create_access_token


def create_user(db: Session, data: UserCreate) -> User:
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail="A user with this email already exists."
        )
    user = User(
    name=data.name,
    email=data.email,
    hashed_password=hash_password(data.password),
    role=data.role if data.role in ["admin", "client"] else "client",
    is_active=True    # ← add this line
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_all_users(db: Session) -> list[User]:
    return db.query(User).all()


def get_user_by_id(db: Session, user_id: int) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    return user


def update_user(db: Session, user_id: int, data: UserUpdate) -> User:
    user = get_user_by_id(db, user_id)
    for field, value in data.dict(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> dict:
    user = get_user_by_id(db, user_id)
    db.delete(user)
    db.commit()
    return {"message": f"User {user.name} deleted."}


def login_user(db: Session, email: str, password: str) -> dict:
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Wrong email or password."
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account has been deactivated. Contact support."
        )
    token = create_access_token({
        "sub": str(user.id),
        "email": user.email,
        "role": user.role
    })
    # Return role and user_id so React knows where to redirect
    return {
    "access_token": token,
    "token_type": "bearer",
    "role": user.role,
    "user_id": user.id,
    "name": user.name      # ← add this
    }