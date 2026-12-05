from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.transaction import TransactionCreate, TransactionResponse
from app.services import transaction_service
from app.repositories import transaction_repository

router = APIRouter(prefix="/transactions", tags=["transactions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=TransactionResponse)
def create_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    user_id = 1
    return transaction_service.create_transaction_service(db, transaction.amount, transaction.type, transaction.description, user_id, transaction.category_id)

@router.get("/", response_model=list[TransactionResponse])
def list_transactions(db: Session = Depends(get_db)):
    user_id = 1
    return transaction_repository.list_transactions_by_user(db, user_id)