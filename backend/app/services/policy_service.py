import json, pathlib
from app.config import settings

POLICIES_PATH = pathlib.Path(settings.MOCK_DATA_DIR) / "us_policies.json"

def _load_policies():
    with POLICIES_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)["programs"]

def recommend_policies_for_user(user_profile: dict, loan_score: int):
    programs = _load_policies()
    eligible = []
    for p in programs:
        threshold = p.get("suggested_score_threshold", 0)
        # basic rule: if loan_score >= threshold OR green_score high and program matches
        if loan_score >= threshold:
            eligible.append(p)
        else:
            # extra rule: green programs may accept lower score if green_score high
            if user_profile.get("green_score", 0) >= 65 and "Green" in p.get("program_name", ""):
                eligible.append(p)
    insights = []
    for p in eligible:
        insights.append({
            "program": p["program_name"],
            "agency": p["agency"],
            "benefit": p["benefit"],
            "message": p.get("monexa_message", ""),
            "apply_link": p["apply_link"]
        })
    summary = f"You currently qualify for {len(insights)} U.S. government programs that can improve your cashflow or innovation potential."
    return {
        "summary": summary,
        "recommended_programs": insights[:3],
        "next_action": "Review eligibility on the linked agency sites."
    }
