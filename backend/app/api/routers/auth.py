from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.crud.user import create_user, get_user_by_email
from app.schemas.token import Token
from app.schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    existing = get_user_by_email(db, user.email)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists",
        )

    return create_user(
        db=db,
        email=user.email,
        full_name=user.full_name,
        hashed_password=hash_password(user.password),
    )


@router.post("/login", response_model=Token)
def login(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    existing = get_user_by_email(db, user.email)

    if existing is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    if not verify_password(
        user.password,
        existing.hashed_password,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    access_token = create_access_token(
        {
            "sub": existing.email,
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }