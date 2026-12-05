from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import auth, categories, transactions, users

app = FastAPI(title="Fintrack API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(transactions.router)

@app.get("/")
def root():
    return {"message": "Fintrack API rodando"}