from sqlalchemy.orm import Session
from .ai_services import generate_response
from .rag_service import build_context
from .analytics import total_spending, spending_by_category
from . import CRUD

def generate_auto_insights(db:Session):

    expenses = CRUD.get_expense(db)

    total = total_spending(db)

    category_data = spending_by_category(db)
    context =   build_context(expenses,category_data,total)

    prompt = f"""
You are a financial advisor AI.

User financial summary:

{context}

Provide 3 short insights about:
- overspending
- spending patterns
- saving tips

Each insight must be one sentence.

"""
    full_response =""

    for token in generate_response(prompt):
        full_response += token

    return full_response

def process_user_question(question:str , db:Session):

    expenses = CRUD.get_expense(db)

    total  = total_spending(db)

    category_data = spending_by_category(db)

    context = build_context(expenses, category_data, total)

    prompt = f"""
You are a financial copilot AI.

Use the financial data below to answer the user's question.

{context}

User Question:
{question}

Provide helpful financial advice in 3 short bullet points.
"""
    
    return generate_response(prompt)

