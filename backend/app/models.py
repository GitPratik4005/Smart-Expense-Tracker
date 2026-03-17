from sqlalchemy import Integer, Column, String, Float, Date, DateTime, Text
from datetime import datetime, UTC
from .database import Base


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    category = Column(String, index=True)
    subcategory = Column(String)
    payment_mode = Column(String)
    date = Column(Date)
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
