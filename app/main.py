from fastapi import FastAPI
from app.database import engine, Base
from app.models import user, category, transaction
from app.routes import users, auth, categories, transactions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Fintrack API")

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(transactions.router)

@app.get("/")
def root():
    return {"message": "Fintrack API rodando"}