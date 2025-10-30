# Simple loan-readiness computation (stubbed). Useful for dynamic calculation if you implement real logic.
def compute_loan_score(monthly_profit: float, expense_volatility: float, reserves: float) -> int:
    # naive weighted score
    score = 0
    # profit weight
    if monthly_profit > 2000:
        score += 40
    elif monthly_profit > 500:
        score += 20
    # volatility (lower is better)
    if expense_volatility < 0.2:
        score += 30
    elif expense_volatility < 0.5:
        score += 15
    # reserves
    if reserves >= 1000:
        score += 30
    elif reserves >= 300:
        score += 10
    return min(100, int(score))
