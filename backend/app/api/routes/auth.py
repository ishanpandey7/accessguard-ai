from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models.user import User

from app.core.security import (
    hash_password,
    verify_password
)

from app.core.jwt_handler import create_access_token


router = APIRouter()


# SIGNUP
@router.post("/signup")
def signup(
    email: str,
    password: str
):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        email=email,
        password=hash_password(password)
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    db.close()

    return {
        "message": "User created successfully"
    }


# LOGIN
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    if not verify_password(
        form_data.password,
        user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token(
        {
            "user_id": user.id
        }
    )

    db.close()

    return {
        "access_token": token,
        "token_type": "bearer"
    }
