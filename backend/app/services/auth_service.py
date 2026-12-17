from sqlalchemy.orm import Session

from fastapi import HTTPException, status

from app.models.user import User
from app.schemas.auth import UserRegister,UserLogin
from app.core.security import hash_password,verify_password

# User Registration

def register_user(db: Session, user_data: UserRegister):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password),
        role="member"
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except Exception:
        db.rollback()
        raise

    return new_user

# User Login

def authenticate_user(db: Session, user_data: UserLogin):

    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if user is None:
        return None

    if not verify_password(user_data.password, user.password_hash):
        return None

    return user