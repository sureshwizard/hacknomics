from fastapi import APIRouter, Request
import json, pathlib
from app.config import settings

router = APIRouter()

MOCK_DIR = pathlib.Path(settings.MOCK_DATA_DIR)
POLICY_FILE = MOCK_DIR / "policy_insight.json"

@router.post("/policy_insight")
async def policy_insight(req: Request):
    """
    Returns U.S. policy insights from mock data.
    Handles empty or invalid JSON input safely.
    Optionally filters by 'category' or 'keyword'.
    """
    body = {}
    try:
        body = await req.json()
        if not isinstance(body, dict):
            body = {}
    except Exception:
        body = {}

    keyword = (body.get("keyword") or body.get("category") or "").lower()

    if not POLICY_FILE.exists():
        return {
            "status": "error",
            "message": "policy_insight.json file missing. Please place it under app/mock_data/json/",
        }

    try:
        data = json.loads(POLICY_FILE.read_text(encoding="utf-8"))
    except Exception as e:
        return {"status": "error", "message": f"Error reading policy_insight.json: {e}"}

    if keyword:
        matched = []
        for p in data.get("key_policies", []):
            haystack = (
                (p.get("title", "") + p.get("description", "") + p.get("impact_area", "")).lower()
            )
            if keyword in haystack:
                matched.append(p)
        if matched:
            return {
                "status": "success",
                "filtered_by": keyword,
                "matched_count": len(matched),
                "matched_policies": matched,
            }
        else:
            return {
                "status": "success",
                "filtered_by": keyword,
                "matched_count": 0,
                "message": f"No policies found related to '{keyword}'.",
                "all_policies": data.get("key_policies", []),
            }

    # If no keyword specified → return all
    return {"status": "success", **data}


@router.get("/policy_insight")
def get_policy_insight():
    """
    Read-only GET version (for browser or swagger testing)
    """
    if not POLICY_FILE.exists():
        return {
            "status": "error",
            "message": "policy_insight.json file missing. Please place it under app/mock_data/json/",
        }
    return json.loads(POLICY_FILE.read_text(encoding="utf-8"))
