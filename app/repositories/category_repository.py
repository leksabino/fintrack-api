from sqlalchemy.orm import Session
from app.models.category import Category

def create_category(db: Session, name: str, description: str = None):
    category = Category(name=name, description=description)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

def list_categories(db: Session):
    return db.query(Category).all()