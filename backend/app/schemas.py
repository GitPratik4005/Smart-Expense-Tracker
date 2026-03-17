from pydantic import BaseModel,Field
from datetime import date

class ExpenseCreate(BaseModel):
    amount:float= Field(..., gt=0)
    category: str
    subcategory : str | None=None
    payment_mode: str
    date : date
    notes: str | None = None

class ExpenseResponse(ExpenseCreate):
    id:int

    class Config:
        from_attributes = True

class CategorySpending(BaseModel):
    amount:float
    category:str

class CopilotQuestion(BaseModel):
    question : str

class CopilotResponse(BaseModel):
    answer : str


