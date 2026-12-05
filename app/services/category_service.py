from sqlalchemy.orm import Session
from app.repositories import category_repository

def create_category_service(db: Session, name: str, description: str = None):
    return category_repository.create_category(db, name, description)