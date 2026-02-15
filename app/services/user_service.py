from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models
from app.security import hash_password, verify_password


def register_user(db: Session, name: str, email: str, password: str, role: str):
    if role not in ["student", "admin"]:
        raise HTTPException(status_code=400, detail="Invalid role. Must be student or admin.")

    existing = db.query(models.User).filter(models.User.email == email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    user = models.User(
        name=name,
        email=email,
        hashed_password=hash_password(password),
        role=role,
        is_active=True
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not user.is_active:
        raise HTTPException(status_code=403, detail="User inactive")

    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return user
