from pydantic import BaseModel
from typing import Optional

class ExpenseIn(BaseModel):
    date: str
    category: str
    amount: float
    note: Optional[str] = None
