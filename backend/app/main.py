from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from .database import engine,SessionLocal
from .models import Base
from . import CRUD,schemas
from .analytics import spending_by_category,total_spending
from .insights import generate_auto_insights,process_user_question
from fastapi.responses import StreamingResponse

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/")
def home():
    return{
        "message": "Smart Expense Tracker is Running"
    }

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/expense', response_model=schemas.ExpenseCreate)
def add_expense(expense: schemas.ExpenseCreate, db:Session = Depends(get_db)):
    return CRUD.create_expense(db,expense)

@app.get('/expense', response_model=list[schemas.ExpenseResponse])
def list_expense(db:Session= Depends(get_db)):
    return CRUD.get_expense(db)

@app.delete('/expense/{expense_id}')
def remove_expense(expense_id: int, db:Session = Depends(get_db)):
    return CRUD.delete_expense(db, expense_id)

@app.get('/analytics/total')
def get_total_spending(db:Session = Depends(get_db)):
    total = total_spending(db)
    return {"tota_spending": total}

@app.get('/analytics/category',response_model=list[schemas.CategorySpending])
def category_spending(db:Session = Depends(get_db)):
    data = spending_by_category(db)
    return [{"category": category, "amount": amount}
            for category,amount in data
    ]

@app.get('/ai/insights/')
def ai_insights(db:Session = Depends(get_db)):
    insights = generate_auto_insights(db)
    return {"insights" : insights}

@app.post('/ai/chat/')
def ai_chat(data: schemas.CopilotQuestion ,db:Session = Depends(get_db)):
    def generate():
        response = process_user_question(data.question,db)
        
        for token in response:
            yield token

    return StreamingResponse(generate(),media_type="text/plain")