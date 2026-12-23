
from fastapi import FastAPI
from app.database import engine, Base
from app.models import Expense
from app.routers.expenses import router as expense_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Expense Tracker API",
    description="Expense Tracker using FastAPI and PostgreSQL",
    version="1.0.0"
)

app.include_router(expense_router)


@app.get("/")
def home():
    return {"message": "Expense Tracker API is running"}
