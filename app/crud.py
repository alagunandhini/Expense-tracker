
from sqlalchemy.orm import Session
from app.models import Expense


# CREATE
def create_expense(db: Session, expense):
    new_expense = Expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense


# READ ALL
def get_all_expenses(db: Session):
    return db.query(Expense).all()


# READ ONE
def get_expense_by_id(db: Session, expense_id: int):
    return db.query(Expense).filter(
        Expense.id == expense_id
    ).first()


# UPDATE
def update_expense(db: Session, expense_id: int, updated_data):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    expense.title = updated_data.title
    expense.amount = updated_data.amount
    expense.category = updated_data.category

    db.commit()
    db.refresh(expense)

    return expense


# DELETE
def delete_expense(db: Session, expense_id: int):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    db.delete(expense)
    db.commit()

    return expense
