from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories import user_repository
from app.core.security import verify_password, create_access_token

def login_service(db: Session, email: str, password: str):
    user = user_repository.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=401, detail="Email ou senha inválidos")
    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Email ou senha inválidos")
    token = create_access_token({"email": user.email})
    return {"access_token": token, "token_type": "bearer"}