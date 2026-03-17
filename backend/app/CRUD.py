from sqlalchemy.orm import Session
from . import models

def create_expense(db:Session, expense):
    db_expense = models.Expense(**expense.dict())
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

def get_expense(db:Session):
    return db.query(models.Expense).all()

def delete_expense(db:Session,expense_id: int):
    expense = db.query(models.Expense).filter(models.Expense.id == expense_id).first()
    if expense:
        db.delete(expense)
        db.commit()
    return expense

