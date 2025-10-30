from pydantic import BaseModel
from typing import Optional

class PolicyInsightRequest(BaseModel):
    user: Optional[str] = "demo_user"
    loan_readiness_score: int
    sector: Optional[str] = None
    green_score: Optional[int] = 0
