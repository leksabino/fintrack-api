from sqlalchemy.orm import Session
from app.models.transaction import Transaction

def create_transaction(db: Session, amount: float, type: str, description: str = None, user_id: int = None, category_id: int = None):
    transaction = Transaction(amount=amount, type=type, description=description, user_id=user_id, category_id=category_id)
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction

def list_transactions_by_user(db: Session, user_id: int):
    return db.query(Transaction).filter(Transaction.user_id == user_id).all()