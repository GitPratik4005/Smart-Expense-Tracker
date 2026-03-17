import requests

BASE_URL = "http://127.0.0.1:8000"


def add_expense(data):
    r = requests.post(f"{BASE_URL}/expense", json=data)
    return r.json()


def get_expenses():
    r = requests.get(f"{BASE_URL}/expense")
    return r.json()


def delete_expense(expense_id):
    r = requests.delete(f"{BASE_URL}/expense/{expense_id}")
    return r.json()


def get_total_spending():
    r = requests.get(f"{BASE_URL}/analytics/total")
    return r.json()


def get_category_spending():
    r = requests.get(f"{BASE_URL}/analytics/category")
    return r.json()


def get_ai_insights():
    r = requests.get(f"{BASE_URL}/ai/insights")
    return r.json()


def ask_ai(question):

    payload = {"question": question}

    r = requests.post(
        f"{BASE_URL}/ai/chat",
        json=payload,
        stream=True
    )

    for line in r.iter_lines():
        if line:
            yield line.decode("utf-8")

    