
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    ExpenseCreate,
    ExpenseCreateResponse,
    ExpenseResponse,
    ExpenseListResponse
)

from app.crud import (
    create_expense,
    get_all_expenses,
    get_expense_by_id,
    update_expense,
    delete_expense
)

router = APIRouter()


# CREATE EXPENSE
@router.post("/expenses", response_model=ExpenseCreateResponse)
def add_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    new_expense = create_expense(db, expense)

    return {
        "message": "Expense added successfully",
        "data": new_expense
    }


# GET ALL EXPENSES
@router.get("/expenses", response_model=ExpenseListResponse)
def get_expenses(db: Session = Depends(get_db)):
    expenses = get_all_expenses(db)

    return {
        "message": "Expenses retrieved successfully",
        "total_expenses": len(expenses),
        "data": expenses
    }


# GET EXPENSE BY ID
@router.get("/expenses/{expense_id}", response_model=ExpenseResponse)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


# UPDATE EXPENSE
@router.put("/expenses/{expense_id}", response_model=ExpenseResponse)
def edit_expense(
    expense_id: int,
    updated_expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    expense = update_expense(db, expense_id, updated_expense)

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


# DELETE EXPENSE
@router.delete("/expenses/{expense_id}")
def remove_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    deleted_expense = delete_expense(db, expense_id)

    if deleted_expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully",
        "data": deleted_expense
    }
