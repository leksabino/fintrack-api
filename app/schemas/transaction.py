from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class TransactionCreate(BaseModel):
    amount: float
    type: str
    description: Optional[str] = None
    category_id: Optional[int] = None

class TransactionResponse(BaseModel):
    id: int
    amount: float
    type: str
    description: Optional[str] = None
    date: datetime
    user_id: int
    category_id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)