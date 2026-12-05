from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories import transaction_repository

def create_transaction_service(db: Session, amount: float, type: str, description: str = None, user_id: int = None, category_id: int = None):
    if type not in ["entrada", "saida"]:
        raise HTTPException(status_code=400, detail="Tipo tem que ser entrada ou saida")
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Valor tem que ser maior que zero")
    return transaction_repository.create_transaction(db, amount, type, description, user_id, category_id)
