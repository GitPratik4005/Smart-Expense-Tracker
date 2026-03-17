from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import Expense

def total_spending(db:Session):
    return db.query(func.sum(Expense.amount)).scalar() or 0

def spending_by_category(db:Session):
    return(db.query(Expense.category, func.sum(Expense.amount))
           .group_by(Expense.category)
           .all()
           )
