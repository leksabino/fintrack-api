from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories import user_repository
from app.core.security import hash_password

def create_user_service(db: Session, name: str, email: str, password: str):
    existing = user_repository.get_user_by_email(db, email)
    if existing:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    hashed = hash_password(password)
    return user_repository.create_user(db, name, email, hashed)