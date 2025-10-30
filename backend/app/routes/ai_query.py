# backend/app/routes/ai_query.py
from fastapi import APIRouter, Request
import csv, pathlib, re, json
from app.config import settings

router = APIRouter()
APP_DIR = pathlib.Path(__file__).resolve().parents[1]
MOCK_DIR = APP_DIR / "mock_data"
LAST_UPLOAD_PATH = MOCK_DIR / "last_uploaded.csv"
EXP_STORE = MOCK_DIR / "expenses_store.json"

def normalize_category(cat: str):
    if not cat:
        return ""
    s = cat.strip().lower()
    s = s.replace("tea leaves", "tea").replace("coffee powder", "coffee")
    s = s.replace("electricity bill", "electricity")
    s = s.replace("plastic cups", "plastic cup")
    s = s.strip()
    return s

def load_expense_rows():
    # Prefer structured JSON store if exists
    try:
        if EXP_STORE.exists():
            return json.loads(EXP_STORE.read_text(encoding="utf-8"))
    except Exception:
        pass
    # Fallback to CSV
    try:
        if LAST_UPLOAD_PATH.exists():
            with open(LAST_UPLOAD_PATH, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                return [r for r in reader]
    except Exception:
        pass
    return []

@router.post("/ai_query")
async def ai_query(req: Request):
    """
    Robust ai_query endpoint:
    - Accepts JSON body: {"query": "..."}
    - Accepts form-data with 'query' field
    - Accepts query param: /api/ai_query?query=...
    - Falls back gracefully if no valid query provided
    """
    q = None

    # 1) Query param
    try:
        q = req.query_params.get("query")
    except Exception:
        q = None

    # 2) JSON body (safe)
    if not q:
        try:
            body = await req.json()
            if isinstance(body, dict):
                q = body.get("query") or body.get("q")
        except Exception:
            q = q or None

    # 3) multipart/form-data
    if not q:
        try:
            form = await req.form()
            q = form.get("query") or form.get("q")
        except Exception:
            pass

    # 4) If still no query, return helpful message (no 500)
    if not q:
        return {"query": None, "result": "No query provided. Send JSON {\"query\":\"...\"}, form 'query', or ?query= in URL."}

    q_text = q.lower()
    rows = load_expense_rows()
    categories_in_data = set(normalize_category(r.get("category","")) for r in rows if r.get("category"))

    # Try to find token that matches a category
    tokens = re.findall(r"[a-zA-Z]+(?:'[a-zA-Z]+)?", q_text)
    found_cat = None
    for t in tokens[::-1]:
        for cat in categories_in_data:
            if t in cat:
                found_cat = cat
                break
        if found_cat:
            break

    if found_cat:
        total = 0.0
        for r in rows:
            if found_cat in normalize_category(r.get("category","")):
                try:
                    total += float(r.get("amount", 0) or 0)
                except:
                    pass
        return {"query": q, "result": f"You spent a total of ₹{total:.2f} on {found_cat}."}

    # fallback to an existing mock file if present
    if "gas" in q_text and "milk" in q_text:
        mock_path = pathlib.Path(settings.MOCK_DATA_DIR) / "ai_query.json"
        if mock_path.exists():
            return json.loads(mock_path.read_text(encoding="utf-8"))

    return {"query": q, "result": "Demo: no matching category found in uploaded data. Try 'How much did I spend on coffee this month?'"}
