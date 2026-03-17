# Smart Expense Tracker

A full-stack AI-powered expense management application built with **FastAPI**, **Streamlit**, and **Ollama**. Track expenses, visualize spending patterns, and get personalized financial insights from a local AI assistant.

---

## Features

### Expense Management
- Add expenses with category, subcategory, payment mode, date, and notes
- View, filter, and delete expenses
- Export expense data as CSV

### Analytics Dashboard
- Total spending, average expense, and transaction count
- Category-wise spending breakdown (interactive donut chart)
- Daily spending trends (line chart)
- Top spending category identification

### AI Financial Assistant
- Auto-generated insights on overspending, patterns, and saving tips
- Interactive chat interface for financial questions
- Streaming AI responses powered by Ollama (phi3 model)
- Context-aware answers using RAG (Retrieval-Augmented Generation)

---

## Tech Stack

| Layer      | Technology                          |
|------------|-------------------------------------|
| Backend    | FastAPI, SQLAlchemy, Pydantic       |
| Frontend   | Streamlit, Plotly, Pandas           |
| Database   | SQLite                              |
| AI/LLM     | Ollama (phi3 model)                 |
| Server     | Uvicorn                             |

---

## Project Structure

```
Smart Expense Tracker/
├── run_app.py                  # Launches all services (Ollama, Backend, Frontend)
├── backend/
│   ├── requirements.txt
│   ├── expenses.db             # SQLite database
│   └── app/
│       ├── main.py             # FastAPI app & route definitions
│       ├── models.py           # SQLAlchemy ORM models
│       ├── schemas.py          # Pydantic validation schemas
│       ├── database.py         # Database engine & session config
│       ├── CRUD.py             # Create, Read, Delete operations
│       ├── analytics.py        # Spending analytics queries
│       ├── ai_services.py      # Ollama API integration
│       ├── rag_service.py      # Context builder for AI prompts
│       └── insights.py         # AI insight generation & chat
└── frontend/
    ├── requirements.txt
    ├── app.py                  # Streamlit main app & navigation
    ├── api_client.py           # HTTP client for backend API
    ├── utils.py                # DataFrame conversion & currency formatting
    ├── services/
    │   └── data_service.py     # Cached data fetching layer
    ├── components/
    │   ├── style.py            # Custom CSS styling
    │   ├── charts.py           # Plotly chart components
    │   ├── layouts.py          # Page header layout
    │   └── metrics.py          # Metric card display
    └── pages/
        ├── dashboard.py        # Dashboard with metrics & charts
        ├── add_expense.py      # Expense entry form
        ├── expenses.py         # Expense list with filters & export
        └── ai_assistant.py     # AI chat & insights interface
```

---

## Prerequisites

- **Python 3.11+**
- **Ollama** installed and the `phi3` model pulled

```bash
# Install Ollama from https://ollama.com
ollama pull phi3
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Smart-Expense-Tracker.git
cd Smart-Expense-Tracker
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

### 3. Set up the frontend

```bash
cd ../frontend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

---

## Running the Application

From the project root directory:

```bash
python run_app.py
```

This starts all three services:
1. **Ollama** server on `http://localhost:11434`
2. **FastAPI** backend on `http://127.0.0.1:8000`
3. **Streamlit** frontend on `http://localhost:8501`

Open your browser at **http://localhost:8501** to use the app.

---

## API Endpoints

| Method | Endpoint                | Description                       |
|--------|-------------------------|-----------------------------------|
| GET    | `/`                     | Health check                      |
| POST   | `/expense`              | Add a new expense                 |
| GET    | `/expense`              | List all expenses                 |
| DELETE | `/expense/{expense_id}` | Delete an expense                 |
| GET    | `/analytics/total`      | Get total spending                |
| GET    | `/analytics/category`   | Get spending by category          |
| GET    | `/ai/insights/`         | Generate AI spending insights     |
| POST   | `/ai/chat/`             | Chat with AI assistant (streamed) |

---

## Database Schema

```sql
CREATE TABLE expenses (
    id            INTEGER PRIMARY KEY,
    amount        FLOAT NOT NULL,
    category      VARCHAR (INDEXED),
    subcategory   VARCHAR,
    payment_mode  VARCHAR,
    date          DATE,
    notes         TEXT,
    created_at    DATETIME WITH TIMEZONE DEFAULT NOW()
);
```

---

## Screenshots

> Add screenshots of the Dashboard, Add Expense form, Expense List, and AI Assistant pages here.

---

## How It Works

1. **Add Expenses** - Fill in amount, category, payment mode, and date via the form
2. **View Dashboard** - See key metrics and interactive charts for spending patterns
3. **Manage Expenses** - Filter by date/category, export to CSV, or delete entries
4. **Ask AI** - Get auto-generated insights or ask questions like _"Where am I spending the most?"_

The AI assistant uses a RAG approach: it pulls your expense data, builds a context summary (total spending, category breakdown, recent transactions), and feeds it to the phi3 model for personalized financial advice.

---

## Currency

All monetary values are displayed in **Indian Rupees (INR)**.

---

## License

This project is open source and available under the [MIT License](LICENSE).
