from pydantic import BaseModel
from typing import List

# Defines a single expense record
class ExpenseItem(BaseModel):
    id: int
    amount: float
    category: str
    date: str  # Expected format: 'YYYY-MM-DD'

# Defines the payload containing a list of expenses
class ExpensePayload(BaseModel):
    expenses: List[ExpenseItem]