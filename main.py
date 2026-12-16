from fastapi import FastAPI

from database import Base, engine

# Importa todos os models para o create_all criar TODAS as tabelas
from app.tables import budgets, categories, transactions, users

from app.routes.auth import router as auth_router
from app.routes.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Finanças")

app.include_router(auth_router)
app.include_router(users_router)