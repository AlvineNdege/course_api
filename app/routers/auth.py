from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import UserRegister, UserLogin, TokenOut
from app.services.user_service import register_user, authenticate_user
from app.security import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(payload: UserRegister, db: Session = Depends(get_db)):
    user = register_user(
        db=db,
        name=payload.name,
        email=payload.email,
        password=payload.password,
        role=payload.role
    )
    return {"message": "User registered successfully", "user_id": user.id}


@router.post("/login", response_model=TokenOut)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    user = authenticate_user(db, payload.email, payload.password)
    token = create_access_token({"user_id": user.id, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}
