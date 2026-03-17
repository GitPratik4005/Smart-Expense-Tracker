from .analytics import total_spending,spending_by_category

def build_context(expenses, category_data, total):
    
    context = f"Total Spending : {total}\n\nCategory breakdown :\n"

    for category,amount in category_data:
        context += f"{category}:{amount}\n"

    context += "\nRecent expenses :\n"

    for expense in expenses[:20]:
        context += f"{expense.category} - {expense.amount}\n"

    return context
